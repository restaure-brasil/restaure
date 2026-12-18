# -*- coding: utf-8 -*-
"""Gera o .zip do plugin para instalar no QGIS (Windows, macOS e Linux).

Uso (na raiz do repositório):
    python scripts/empacotar.py

Cria dist/restaure-<versão>.zip com a pasta restaure/ dentro, como o QGIS e o
repositório de plugins esperam. Entram só os arquivos do Git (rastreados ou
novos não ignorados), sem o que é de desenvolvimento.

Por que não compactar a pasta à mão: zips feitos no Windows podem gravar os
caminhos com "\\" e sem permissões Unix, e aí o plugin não instala direito
no macOS e no Linux. Aqui os caminhos usam "/" e os arquivos saem com
permissão de leitura (0644)."""
import configparser
import os
import subprocess
import sys
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA_NO_ZIP = "restaure"

# fora do pacote: desenvolvimento, documentação longa e o fonte da tradução
FORA = ("scripts/", "dist/", "tests/", "docs/", "i18n/restaure_en.ts", ".")
DENTRO_DE_DOCS = ("docs/images/",)


def arquivos_do_git():
    saida = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=RAIZ, check=True, capture_output=True,
    ).stdout.decode("utf-8")
    for rel in sorted(set(saida.splitlines())):
        if not rel or not os.path.isfile(os.path.join(RAIZ, rel)):
            continue  # apagado no disco mas ainda no índice
        if rel.startswith(DENTRO_DE_DOCS):
            yield rel
        elif not rel.startswith(FORA) and "__pycache__" not in rel and not rel.endswith(".pyc"):
            yield rel


def main():
    meta = configparser.ConfigParser()
    meta.read(os.path.join(RAIZ, "metadata.txt"), encoding="utf-8")
    versao = meta["general"]["version"]

    qm = os.path.join(RAIZ, "i18n", "restaure_en.qm")
    ts = os.path.join(RAIZ, "i18n", "restaure_en.ts")
    if not os.path.isfile(qm):
        print("aviso: i18n/restaure_en.qm não existe; o plugin sairá só em português.")
    elif os.path.getmtime(ts) > os.path.getmtime(qm):
        print("aviso: o .ts é mais novo que o .qm; rode scripts/traducao.py antes.")

    destino = os.path.join(RAIZ, "dist", "restaure-{}.zip".format(versao))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    total = 0
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel in arquivos_do_git():
            info = zipfile.ZipInfo.from_file(os.path.join(RAIZ, rel), PASTA_NO_ZIP + "/" + rel)
            info.create_system = 3  # Unix: as permissões abaixo valem no macOS e no Linux
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            with open(os.path.join(RAIZ, rel), "rb") as f:
                zf.writestr(info, f.read())
            total += 1
    print("{} ({} arquivos)".format(os.path.relpath(destino, RAIZ), total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
