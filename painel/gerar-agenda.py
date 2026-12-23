"""Gera agenda/AAAA-MM-DD-HHMM.ics, um aviso diário repetido por 7 dias para cada data e horário que o painel oferece.
Uso: python3 gerar-agenda.py 2026-12-23 2027-03-31  (ao mudar a data final, mude LAST em index.html)
O horário não leva fuso, para valer a hora local de cada leitor."""
import sys
from datetime import date, timedelta
from pathlib import Path

HORAS = ('0800', '1230', '1800', '2000')  # as mesmas de HORAS em index.html
LINK = 'https://entreoticeotac.com.br/painel/'
pasta = Path(__file__).parent / 'agenda'
pasta.mkdir(exist_ok=True)
dia, fim = map(date.fromisoformat, sys.argv[1:3])
while dia <= fim:
    for h in HORAS:
        d = f'{dia:%Y%m%d}'
        linhas = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Entre o Tic e o Tac//Painel dos 30 dias//PT', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
                  'BEGIN:VEVENT', f'UID:painel-{d}-{h}@entreoticeotac.com.br', f'DTSTAMP:{d}T000000Z', f'DTSTART:{d}T{h}00', 'DURATION:PT15M',
                  'RRULE:FREQ=DAILY;COUNT=7', 'SUMMARY:Seu passo de hoje', 'DESCRIPTION:Abra o painel e escolha o tamanho da tarefa.\\n', f' {LINK}', f'URL:{LINK}',
                  'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:Seu passo de hoje', 'TRIGGER:PT0S', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR', '']
        (pasta / f'{dia}-{h}.ics').write_text('\r\n'.join(linhas), encoding='utf-8', newline='')
    dia += timedelta(1)
