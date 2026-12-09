import random

def scelta_pc():
  segni = ['Sasso', 'Carta', 'Forbice']
  scelta_pc = random.choice(segni)
  
  return scelta_pc


vittorie = 0
sconfitte = 0
pareggi = 0


while True:
  print('=' * 20)
  print('SASSO CARTA FORBICI')
  print('=' * 20)
  print('[1] Gioca \n[2] Esci')
  scelta = int(input('Fai la tua scelta: '))
  print(scelta)
  print('=' * 20)
  
  if scelta == 1:
    computer = scelta_pc()
    print('=' * 20)
    print('[1] Sasso \n[2] Carta \n[3] Forbice')
    scelta = int(input('Fai la tua scelta: '))
    print(scelta)
    
    if scelta == 1:
      
      if computer == 'Sasso':
        print('Pareggio, il pc ha scelto sasso')
        pareggi += 1
        print(f'Vittorie: {vittorie} \nSconfitte: {sconfitte} \nPareggi: {pareggi}')
      elif computer == 'Carta':
        print('Hai perso, il pc ha scelto carta')
        sconfitte += 1
        print(f'Vittorie: {vittorie} \nSconfitte: {sconfitte} \nPareggi: {pareggi}')
      elif computer == 'Forbice':
        print('Hai vinto, il pc ha scelto forbice')
        vittorie += 1
        print(f'Vittorie: {vittorie} \nSconfitte: {sconfitte} \nPareggi: {pareggi}')
    elif scelta == 2:
      
      if computer == 'Sasso':
        print('Hai vinto, il pc ha scelto sasso')
        vittorie += 1
        print(f'Vittorie: {vittorie} \nSconfitte: {sconfitte} \nPareggi: {pareggi}')
      elif computer == 'Carta':
        print('Pareggio, il pc ha scelto carta')
        pareggi += 1
        print(f'Vittorie: {vittorie} \nSconfitte: {sconfitte} \nPareggi: {pareggi}')
      elif computer == 'Forbice':
        print('Hai perso, il pc ha scelto forbice')
        sconfitte += 1
        print(f'Vittorie: {vittorie} \nSconfitte: {sconfitte} \nPareggi: {pareggi}')
    elif scelta == 3:
      
      if computer == 'Sasso':
        print('Hai vinto, il pc ha scelto sasso')
        vittorie += 1
        print(f'Vittorie: {vittorie} \nSconfitte: {sconfitte} \nPareggi: {pareggi}')
      elif computer == 'Carta':
        print('Hai perso, il pc ha scelto carta')
        sconfitte += 1
        print(f'Vittorie: {vittorie} \nSconfitte: {sconfitte} \nPareggi: {pareggi}')
      elif computer == 'Forbice':
        print('Pareggio, il pc ha scelto forbice')
        pareggi += 1
        print(f'Vittorie: {vittorie} \nSconfitte: {sconfitte} \nPareggi: {pareggi}')
    else:
      print('opzione non valida')
    print('=' * 20)
  elif scelta == 2:
    print('Arrivederci')
    break
  else:
    print('opzione non valida')