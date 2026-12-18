# -*- coding: utf-8 -*-
"""Atualiza a tradução para inglês do plugin.

Uso (na raiz do repositório):
    python scripts/traducao.py [--lrelease CAMINHO]

1. Procura no código todas as chamadas tr("texto") / self.tr("texto").
2. Atualiza i18n/restaure_en.ts: textos novos entram como "unfinished",
   traduções existentes são mantidas e textos que sumiram do código ficam
   como "obsolete". Traduza os pendentes no Qt Linguist (ou editando o .ts).
3. Compila i18n/restaure_en.qm com o lrelease (do Qt5, Qt6 ou PySide6),
   se encontrado no PATH ou informado em --lrelease.

O contexto é sempre "Restaure", o mesmo de traducao.tr()."""
import argparse
import ast
import os
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TS = os.path.join(RAIZ, "i18n", "restaure_en.ts")
QM = os.path.join(RAIZ, "i18n", "restaure_en.qm")
CONTEXTO = "Restaure"
IGNORAR = {"ext_libs", "recursos", "scripts", "dist", "__pycache__", ".git", "docs", "i18n"}


def arquivos_python():
    for pasta, subpastas, arquivos in os.walk(RAIZ):
        subpastas[:] = sorted(d for d in subpastas if d not in IGNORAR and not d.startswith("."))
        for nome in sorted(arquivos):
            if nome.endswith(".py"):
                yield os.path.join(pasta, nome)


def _e_tr(no):
    f = no.func
    return (isinstance(f, ast.Name) and f.id == "tr") or (isinstance(f, ast.Attribute) and f.attr == "tr")


def extrair():
    """[(texto, arquivo_relativo, linha)] na ordem do código; avisa tr() sem texto literal."""
    achados, problemas = [], []
    for caminho in arquivos_python():
        rel = os.path.relpath(caminho, RAIZ).replace(os.sep, "/")
        with open(caminho, encoding="utf-8") as f:
            arvore = ast.parse(f.read(), caminho)
        for no in ast.walk(arvore):
            if isinstance(no, ast.Call) and _e_tr(no) and no.args:
                arg = no.args[0]
                if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                    achados.append((arg.value, rel, no.lineno))
                else:
                    problemas.append("{}:{}".format(rel, no.lineno))
    achados.sort(key=lambda a: (a[1], a[2]))
    return achados, problemas


def ler_ts():
    """{texto: (traducao, tipo)} do .ts atual."""
    if not os.path.exists(TS):
        return {}
    traducoes = {}
    for msg in ET.parse(TS).getroot().iter("message"):
        origem = msg.findtext("source") or ""
        t = msg.find("translation")
        traducoes[origem] = ((t.text or "") if t is not None else "", t.get("type") if t is not None else None)
    return traducoes


def escrever_ts(achados, antigas):
    raiz = ET.Element("TS", version="2.1", language="en", sourcelanguage="pt_BR")
    ctx = ET.SubElement(raiz, "context")
    ET.SubElement(ctx, "name").text = CONTEXTO
    vistos = {}
    for texto, arq, linha in achados:
        if texto in vistos:
            ET.SubElement(vistos[texto], "location", filename="../" + arq, line=str(linha))
            continue
        msg = ET.SubElement(ctx, "message")
        vistos[texto] = msg
        ET.SubElement(msg, "location", filename="../" + arq, line=str(linha))
        ET.SubElement(msg, "source").text = texto
        traducao, tipo = antigas.get(texto, ("", "unfinished"))
        t = ET.SubElement(msg, "translation")
        t.text = traducao
        if not traducao or tipo == "unfinished":
            t.set("type", "unfinished")
    # textos que saíram do código: mantidos como obsoletos (o lrelease os ignora)
    for texto, (traducao, _) in antigas.items():
        if texto not in vistos and traducao:
            msg = ET.SubElement(ctx, "message")
            ET.SubElement(msg, "source").text = texto
            ET.SubElement(msg, "translation", type="obsolete").text = traducao
    # move as <location> para antes do <source>, como o Qt Linguist espera
    for msg in ctx.iter("message"):
        locs = msg.findall("location")
        for loc in locs:
            msg.remove(loc)
        for i, loc in enumerate(locs):
            msg.insert(i, loc)
    ET.indent(raiz)  # Python 3.9+
    os.makedirs(os.path.dirname(TS), exist_ok=True)
    with open(TS, "wb") as f:
        f.write(b'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE TS>\n')
        f.write(ET.tostring(raiz, encoding="utf-8"))
        f.write(b"\n")
    return len(vistos), sum(1 for t in ctx.iter("translation") if t.get("type") == "unfinished")


def achar_lrelease(informado):
    if informado:
        return informado
    for nome in ("lrelease", "lrelease-qt5", "lrelease-qt6", "pyside6-lrelease"):
        caminho = shutil.which(nome)
        if caminho:
            return caminho
    return None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lrelease", help="caminho do lrelease (se não estiver no PATH)")
    args = p.parse_args()

    achados, problemas = extrair()
    total, pendentes = escrever_ts(achados, ler_ts())
    print("{}: {} textos, {} sem tradução".format(os.path.relpath(TS, RAIZ), total, pendentes))
    for local in problemas:
        print("aviso: tr() sem texto literal (não entra na tradução) em", local)

    lrelease = achar_lrelease(args.lrelease)
    if not lrelease:
        print("lrelease não encontrado: o .qm não foi atualizado (use --lrelease CAMINHO).")
        return 1
    subprocess.run([lrelease, TS, "-qm", QM], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
