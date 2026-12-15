# -*- coding: utf-8 -*-
"""Cálculos geodésicos (sem dependência do QGIS).

- Problema geodésico inverso (Vincenty) no elipsoide GRS80 (SIRGAS 2000)
- Conversão geodésica -> ECEF -> SGL (ENU, origem no centroide)
- Formatação no padrão dos memoriais do SIGEF
"""
import math

A = 6378137.0
F = 1 / 298.257222101  # GRS80
B = A * (1 - F)
E2 = F * (2 - F)


def inverso(lat1, lon1, lat2, lon2):
    """Azimute (graus, 0-360) e distância elipsoidal (m) de 1 para 2. Vincenty."""
    if abs(lat1 - lat2) < 1e-12 and abs(lon1 - lon2) < 1e-12:
        return 0.0, 0.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    L = math.radians(lon2 - lon1)
    U1 = math.atan((1 - F) * math.tan(phi1))
    U2 = math.atan((1 - F) * math.tan(phi2))
    sinU1, cosU1 = math.sin(U1), math.cos(U1)
    sinU2, cosU2 = math.sin(U2), math.cos(U2)
    lam = L
    for _ in range(200):
        sinL, cosL = math.sin(lam), math.cos(lam)
        sinS = math.sqrt((cosU2 * sinL) ** 2 + (cosU1 * sinU2 - sinU1 * cosU2 * cosL) ** 2)
        if sinS == 0:
            return 0.0, 0.0
        cosS = sinU1 * sinU2 + cosU1 * cosU2 * cosL
        sig = math.atan2(sinS, cosS)
        sinA = cosU1 * cosU2 * sinL / sinS
        cos2A = 1 - sinA ** 2
        cos2Sm = cosS - 2 * sinU1 * sinU2 / cos2A if cos2A != 0 else 0.0
        C = F / 16 * cos2A * (4 + F * (4 - 3 * cos2A))
        lam_old = lam
        lam = L + (1 - C) * F * sinA * (sig + C * sinS * (cos2Sm + C * cosS * (-1 + 2 * cos2Sm ** 2)))
        if abs(lam - lam_old) < 1e-13:
            break
    u2 = cos2A * (A ** 2 - B ** 2) / B ** 2
    AA = 1 + u2 / 16384 * (4096 + u2 * (-768 + u2 * (320 - 175 * u2)))
    BB = u2 / 1024 * (256 + u2 * (-128 + u2 * (74 - 47 * u2)))
    dS = BB * sinS * (cos2Sm + BB / 4 * (cosS * (-1 + 2 * cos2Sm ** 2)
                                         - BB / 6 * cos2Sm * (-3 + 4 * sinS ** 2) * (-3 + 4 * cos2Sm ** 2)))
    s = B * AA * (sig - dS)
    az = math.atan2(cosU2 * math.sin(lam), cosU1 * sinU2 - sinU1 * cosU2 * math.cos(lam))
    return (math.degrees(az) + 360.0) % 360.0, s


def geod_para_ecef(lat, lon, h):
    phi, lam = math.radians(lat), math.radians(lon)
    N = A / math.sqrt(1 - E2 * math.sin(phi) ** 2)
    return ((N + h) * math.cos(phi) * math.cos(lam),
            (N + h) * math.cos(phi) * math.sin(lam),
            (N * (1 - E2) + h) * math.sin(phi))


def sgl(pontos, origem):
    """pontos: [(lat, lon, h)], origem: (lat, lon, h) -> [(e, n, u)] no SGL."""
    lat0, lon0, h0 = origem
    x0, y0, z0 = geod_para_ecef(lat0, lon0, h0)
    phi, lam = math.radians(lat0), math.radians(lon0)
    sphi, cphi, slam, clam = math.sin(phi), math.cos(phi), math.sin(lam), math.cos(lam)
    out = []
    for lat, lon, h in pontos:
        x, y, z = geod_para_ecef(lat, lon, h)
        dx, dy, dz = x - x0, y - y0, z - z0
        e = -slam * dx + clam * dy
        n = -sphi * clam * dx - sphi * slam * dy + cphi * dz
        u = cphi * clam * dx + cphi * slam * dy + sphi * dz
        out.append((e, n, u))
    return out


def area_shoelace(xy):
    s = 0.0
    n = len(xy)
    for i in range(n):
        x1, y1 = xy[i][0], xy[i][1]
        x2, y2 = xy[(i + 1) % n][0], xy[(i + 1) % n][1]
        s += x1 * y2 - x2 * y1
    return s / 2.0


# ---------------------------------------------------------------- formatação
def _virgula(txt):
    return txt.replace('.', ',')


def num(v, casas=2):
    """1234.5 -> '1.234,50'"""
    if v is None:
        return ''
    s = f"{v:,.{casas}f}"
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')


def dms(graus, casas=3, sinal=True):
    """-63.5 -> -63°30'00,000\""""
    neg = graus < 0
    g = abs(graus)
    d = int(g)
    m_total = (g - d) * 60
    m = int(m_total)
    s = (m_total - m) * 60
    s = round(s, casas)
    if s >= 60:
        s -= 60
        m += 1
    if m >= 60:
        m -= 60
        d += 1
    txt = f"{d}°{m:02d}'" + _virgula(f"{s:0{3 + casas if casas else 2}.{casas}f}") + '"'
    return ('-' if (neg and sinal) else '') + txt


def azimute_txt(az):
    """Azimute no formato do SIGEF: 123°45'06\" (segundos inteiros)."""
    total = int(round(az * 3600)) % (360 * 3600)
    d, r = divmod(total, 3600)
    m, s = divmod(r, 60)
    return f"{d}°{m:02d}'{s:02d}\""


def zona_utm(lon):
    return int((lon + 180) // 6) + 1


def epsg_sirgas_utm(lon, lat):
    """EPSG SIRGAS 2000 / UTM (31972-31985). Sul: 31978 (18S) ... 31985 (25S)."""
    z = zona_utm(lon)
    if lat < 0 and 17 <= z <= 25:
        return 31977 + (z - 17)
    if lat >= 0 and 17 <= z <= 22:
        return 31971 + (z - 17)
    return 31977 + (z - 17)


def mc_zona(zona):
    return -183 + 6 * zona
