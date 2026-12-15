# -*- coding: utf-8 -*-
"""Gerador mínimo de .docx (WordprocessingML) sem bibliotecas externas.
O QGIS não traz python-docx, então o arquivo é montado à mão.
"""
import zipfile
from xml.sax.saxutils import escape

EMU_CM = 360000
TW_CM = 567  # twips por cm (aprox.)

A4_W, A4_H = 11906, 16838


_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
_CT = "application/vnd.openxmlformats-officedocument.wordprocessingml"


def _esc(t):
    return escape(str(t), {'"': "&quot;"})


def _run(texto, b=False, i=False, size=None, cor=None, fonte=None):
    rpr = ""
    if fonte:
        rpr += f'<w:rFonts w:ascii="{fonte}" w:hAnsi="{fonte}" w:cs="{fonte}"/>'
    if b:
        rpr += "<w:b/>"
    if i:
        rpr += "<w:i/>"
    if cor:
        rpr += f'<w:color w:val="{cor}"/>'
    if size:
        rpr += f'<w:sz w:val="{int(size * 2)}"/><w:szCs w:val="{int(size * 2)}"/>'
    rpr = f"<w:rPr>{rpr}</w:rPr>" if rpr else ""
    linhas = str(texto).split("\n")

    def _linha(ln):  # U+2011 vira hífen inquebrável do Word
        return '<w:noBreakHyphen/>'.join(f'<w:t xml:space="preserve">{_esc(p)}</w:t>' for p in ln.split("\u2011"))
    corpo = '<w:br/>'.join(_linha(ln) for ln in linhas)
    return f"<w:r>{rpr}{corpo}</w:r>"


def _runs(conteudo, **fmt):
    """conteudo: str ou lista de (texto, {fmt})"""
    if isinstance(conteudo, (list, tuple)):
        out = ""
        for item in conteudo:
            if isinstance(item, str):
                out += _run(item, **fmt)
            else:
                f = dict(fmt)
                f.update(item[1])
                out += _run(item[0], **f)
        return out
    return _run(conteudo, **fmt)


def _ppr(align=None, antes=0, depois=6, entre=None, extra="", marca=None):
    p = ""
    if antes or depois is not None:
        linha = f' w:line="{int(entre * 240)}" w:lineRule="auto"' if entre else ""
        p += f'<w:spacing w:before="{int(antes * 20)}" w:after="{int((depois or 0) * 20)}"{linha}/>'
    if align:
        p += f'<w:jc w:val="{align}"/>'
    p += extra
    if marca:
        p += f'<w:rPr><w:sz w:val="{int(marca * 2)}"/><w:szCs w:val="{int(marca * 2)}"/></w:rPr>'
    return f"<w:pPr>{p}</w:pPr>" if p else ""


class Docx:
    def __init__(self, fonte="Arial", tamanho=11):
        self.corpo = []
        self.imagens = []  # (nome, bytes)
        self.fonte = fonte
        self.tamanho = tamanho
        self._secao_atual = {"orient": "portrait", "margem": 2.0}

    # ---------------------------------------------------------------- blocos
    def paragrafo(self, conteudo="", align=None, b=False, size=None, antes=0, depois=6,
                  entre=None, i=False, quebra_antes=False):
        extra = "<w:pageBreakBefore/>" if quebra_antes else ""
        self.corpo.append("<w:p>" + _ppr(align, antes, depois, entre, extra)
                          + _runs(conteudo, b=b, i=i, size=size) + "</w:p>")

    def quebra_pagina(self):
        self.corpo.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')

    def tabela(self, linhas, larguras_cm, size=9, bordas=True, repetir_cabecalho=False):
        """linhas: lista de listas de células. Célula = str ou dict:
        {'t': texto|runs, 'span': n, 'b': bool, 'shade': 'D9D9D9', 'align': 'center', 'size': pt}
        """
        grid = "".join(f'<w:gridCol w:w="{int(w * TW_CM)}"/>' for w in larguras_cm)
        tot = int(sum(larguras_cm) * TW_CM)
        bd = ""
        if bordas:
            bd = ("<w:tblBorders>" + "".join(
                f'<w:{k} w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                for k in ("top", "left", "bottom", "right", "insideH", "insideV")) + "</w:tblBorders>")
        xml = (f'<w:tbl><w:tblPr><w:tblW w:w="{tot}" w:type="dxa"/><w:jc w:val="center"/>{bd}'
               '<w:tblLayout w:type="fixed"/>'
               '<w:tblCellMar><w:left w:w="70" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar>'
               f'</w:tblPr><w:tblGrid>{grid}</w:tblGrid>')
        for li, linha in enumerate(linhas):
            alt_img = max([c["img"][2] for c in linha if isinstance(c, dict) and c.get("img")] or [0])
            alt_tr = f'<w:trHeight w:val="{int((alt_img + 0.3) * TW_CM)}" w:hRule="atLeast"/>' if alt_img else ""
            trpr = (f"<w:trPr>{alt_tr}<w:tblHeader/><w:cantSplit/></w:trPr>" if (repetir_cabecalho and li == 0)
                    else f"<w:trPr>{alt_tr}<w:cantSplit/></w:trPr>")
            xml += f"<w:tr>{trpr}"
            col = 0
            for cel in linha:
                if not isinstance(cel, dict):
                    cel = {"t": cel}
                span = cel.get("span", 1)
                w = int(sum(larguras_cm[col:col + span]) * TW_CM)
                col += span
                tcpr = f'<w:tcW w:w="{w}" w:type="dxa"/>'
                if span > 1:
                    tcpr += f'<w:gridSpan w:val="{span}"/>'
                if cel.get("shade"):
                    tcpr += f'<w:shd w:val="clear" w:color="auto" w:fill="{cel["shade"]}"/>'
                tcpr += '<w:vAlign w:val="center"/>'
                conteudo = cel.get("t", "")
                if cel.get("img"):
                    tcpr = tcpr.replace('<w:vAlign w:val="center"/>', "")
                    tcpr += ('<w:tcMar><w:top w:w="60" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/>'
                             '</w:tcMar><w:vAlign w:val="center"/>')
                    corpo_cel = self._img_run(*cel["img"])
                else:
                    corpo_cel = _runs(conteudo, b=cel.get("b", False), size=cel.get("size", size))
                xml += (f"<w:tc><w:tcPr>{tcpr}</w:tcPr><w:p>"
                        + _ppr(cel.get("align"), 0, 0, marca=cel.get("size", size))
                        + corpo_cel + "</w:p></w:tc>")
            xml += "</w:tr>"
        xml += "</w:tbl>"
        self.corpo.append(xml)
        self.paragrafo("", depois=0, size=4)

    def _img_run(self, png_bytes, largura_cm, altura_cm):
        n = len(self.imagens) + 1
        nome = f"image{n}.png"
        rid = f"rIdImg{n}"
        self.imagens.append((nome, png_bytes))
        cx, cy = int(largura_cm * EMU_CM), int(altura_cm * EMU_CM)
        return (
            '<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
            f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{n}" name="Imagem {n}"/>'
            '<wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
            '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{n}" name="{nome}"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
            '</a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')

    def imagem(self, png_bytes, largura_cm, altura_cm, align="center", depois=0):
        self.corpo.append(f"<w:p>{_ppr(align, 0, depois)}"
                          + self._img_run(png_bytes, largura_cm, altura_cm) + "</w:p>")

    # ---------------------------------------------------------------- seções
    @staticmethod
    def _sectpr(orient, margem, tamanho=None):
        mg = int(margem * TW_CM)
        if tamanho:
            pg = f'<w:pgSz w:w="{int(tamanho[0] * TW_CM)}" w:h="{int(tamanho[1] * TW_CM)}"/>'
        elif orient == "landscape":
            pg = f'<w:pgSz w:w="{A4_H}" w:h="{A4_W}" w:orient="landscape"/>'
        else:
            pg = f'<w:pgSz w:w="{A4_W}" w:h="{A4_H}"/>'
        return (f"<w:sectPr>{pg}<w:pgMar w:top=\"{mg}\" w:right=\"{mg}\" w:bottom=\"{mg}\" "
                f"w:left=\"{mg}\" w:header=\"0\" w:footer=\"0\" w:gutter=\"0\"/></w:sectPr>")

    def nova_secao(self, orient="portrait", margem=2.0, tamanho=None):
        """Fecha a seção atual e começa outra (nova página)."""
        s = self._secao_atual
        self.corpo.append("<w:p><w:pPr>" + self._sectpr(s["orient"], s["margem"], s.get("tamanho"))
                          + "</w:pPr></w:p>")
        self._secao_atual = {"orient": orient, "margem": margem, "tamanho": tamanho}

    # ---------------------------------------------------------------- saída
    def salvar(self, caminho):
        s = self._secao_atual
        ns = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
              'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
              'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
              'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
              'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"')
        doc = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {ns}><w:body>'
               + "".join(self.corpo) + self._sectpr(s["orient"], s["margem"], s.get("tamanho"))
               + "</w:body></w:document>")
        styles = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            '<w:docDefaults><w:rPrDefault><w:rPr>'
            f'<w:rFonts w:ascii="{self.fonte}" w:hAnsi="{self.fonte}" w:cs="{self.fonte}" w:eastAsia="{self.fonte}"/>'
            f'<w:sz w:val="{self.tamanho * 2}"/><w:szCs w:val="{self.tamanho * 2}"/><w:lang w:val="pt-BR"/>'
            '</w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/>'
            '</w:pPr></w:pPrDefault></w:docDefaults>'
            '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>'
            '</w:styles>')
        rels_doc = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                    f'<Relationship Id="rIdStyles" Type="{_REL}/styles" Target="styles.xml"/>'
                    + "".join(
                        f'<Relationship Id="rIdImg{i + 1}" Type="{_REL}/image" Target="media/{nome}"/>'
                        for i, (nome, _) in enumerate(self.imagens))
                    + "</Relationships>")
        ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
              '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
              '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
              '<Default Extension="xml" ContentType="application/xml"/>'
              '<Default Extension="png" ContentType="image/png"/>'
              f'<Override PartName="/word/document.xml" ContentType="{_CT}.document.main+xml"/>'
              f'<Override PartName="/word/styles.xml" ContentType="{_CT}.styles+xml"/>'
              '</Types>')
        rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                f'<Relationship Id="rId1" Type="{_REL}/officeDocument" Target="word/document.xml"/>'
                '</Relationships>')
        with zipfile.ZipFile(caminho, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml", ct)
            z.writestr("_rels/.rels", rels)
            z.writestr("word/document.xml", doc)
            z.writestr("word/styles.xml", styles)
            z.writestr("word/_rels/document.xml.rels", rels_doc)
            for nome, dados in self.imagens:
                z.writestr("word/media/" + nome, dados)
