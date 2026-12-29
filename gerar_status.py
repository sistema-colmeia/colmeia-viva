# -*- coding: utf-8 -*-
"""Gera status.svg a partir de estado.json — retrato público da Colmeia.
Roda no GitHub Actions a cada 30 min: carimbo de hora real (America/Sao_Paulo),
período do dia real e contagens calculadas do arquivo de estado. Nada inventado."""
import json, datetime
from zoneinfo import ZoneInfo

e = json.load(open('estado.json', encoding='utf-8'))
agora = datetime.datetime.now(ZoneInfo('America/Sao_Paulo'))
h = agora.hour
periodo = 'Manhã' if 5 <= h < 12 else ('Tarde' if 12 <= h < 18 else 'Noite')
contagem = {}
total = 0
for s in e['salas']:
    for a in s['abelhas']:
        contagem[a['estado']] = contagem.get(a['estado'], 0) + 1
        total += 1
resumo = ' · '.join(f"{n} {k.lower()}" for k, n in sorted(contagem.items(), key=lambda x: -x[1]))

W = 1200
cols = 3
rows = (len(e['salas']) + cols - 1) // cols
RH = 118
H = 150 + rows * (RH + 14) + 46
p = []
p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
p.append(f'<rect width="{W}" height="{H}" rx="18" fill="#141414"/><rect width="{W}" height="{H}" rx="18" fill="none" stroke="#FFC400" stroke-width="2"/>')
p.append('<circle cx="52" cy="58" r="22" fill="#FFC400"/><path d="M 41 39 L 41 77 M 53 36 L 53 80" stroke="#141414" stroke-width="6"/><ellipse cx="46" cy="30" rx="13" ry="7" fill="#EAF2F8"/>')
p.append(f'<text x="90" y="66" font-family="Verdana,sans-serif" font-size="30" font-weight="bold" fill="#FFC400">COLMEIA — STATUS</text>')
p.append(f'<circle cx="1060" cy="50" r="7" fill="#E74C3C"><animate attributeName="opacity" values="1;0.15;1" dur="1.6s" repeatCount="indefinite"/></circle>')
p.append(f'<text x="1076" y="57" font-family="Verdana,sans-serif" font-size="15" font-weight="bold" fill="#E74C3C">AO VIVO</text>')
p.append(f'<text x="90" y="98" font-family="Verdana,sans-serif" font-size="16" fill="#F5F2EB">{periodo} na Colmeia · atualizado em {agora:%d/%m/%Y às %H:%M} (horário de Brasília)</text>')
p.append(f'<text x="90" y="124" font-family="Verdana,sans-serif" font-size="15" fill="#AAA59B">{total} robôs no retrato: {resumo}</text>')
gx, gy, gw, gap = 40, 150, 360, 20
for i, s in enumerate(e['salas']):
    x = gx + (i % cols) * (gw + gap); y = gy + (i // cols) * (RH + 14)
    p.append(f'<rect x="{x}" y="{y}" width="{gw}" height="{RH}" rx="12" fill="#1E1E1E" stroke="#FFC400" stroke-opacity="0.4"/>')
    p.append(f'<text x="{x+18}" y="{y+30}" font-family="Verdana,sans-serif" font-size="16" font-weight="bold" fill="#F5F2EB">{s["nome"].upper()}</text>')
    yy = y + 58
    for a in s['abelhas']:
        cor = e['cores'][a['estado']]
        p.append(f'<circle cx="{x+26}" cy="{yy-5}" r="6" fill="{cor}"/>')
        p.append(f'<text x="{x+42}" y="{yy}" font-family="Verdana,sans-serif" font-size="14" fill="#F5F2EB">{a["nome"]}</text>')
        p.append(f'<text x="{x+gw-16}" y="{yy}" font-family="Verdana,sans-serif" font-size="12" fill="{cor}" text-anchor="end">{a["estado"]}</text>')
        yy += 24
p.append(f'<text x="40" y="{H-16}" font-family="Verdana,sans-serif" font-size="12" fill="#AAA59B">Retrato v1 da operação (mesmo estado da página). Imagem regenerada automaticamente pelo GitHub Actions a cada 30 min.</text>')
p.append('</svg>')
novo = '\n'.join(p)
import os, re
if os.path.exists('status.svg'):
    velho = open('status.svg', encoding='utf-8').read()
    norm = lambda t: re.sub(r'atualizado em [^<]+', 'atualizado em X', t)
    if norm(velho) == norm(novo):
        print('status.svg sem mudança real — arquivo mantido, robô não commita')
        raise SystemExit(0)
open('status.svg', 'w', encoding='utf-8').write(novo)
print('status.svg gerado:', agora.isoformat(), '|', resumo)
