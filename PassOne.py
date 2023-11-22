opcode = {'STL': '14',
          'JSUB': '48',
          'RSUB': '4C',
          'LDA': '00',
          'COMP': '28',
          'JEQ': '30',
          'J' : '02',
          'STA': '0c',
          'RSUB' : '4C',
          'LDL': '08',
          'LDX': '04',
          'TD': 'E0',
          'RD': 'D8',
          'TIX': '2C',
          'JLT': '38',
          'STX': '10',
          'LDCH' : '50',
          'STCH': '54',
          'WD': 'DC'}


inpFile = open('input.asm', 'r')
outFile = open('intermediate_file.txt', 'w')

firstLine = inpFile.readline()
outFile.write(firstLine)
LF = firstLine.strip().split()
Loc = int(LF[2],16)


for n in inpFile.readlines():
    line = n.strip().split()
    if line[0] != '.' : 
        
        outFile.write(f'{Loc:04X} {n.strip()}\n')
        
        if line[1] in opcode or line[1] == 'WORD':
            Loc += 3
        
        elif line[1] == 'BYTE':
            byte_type = line[2][0]
            if byte_type == 'X':
                Loc += 1
            elif byte_type == 'C':
                ascii_data = line[2][2:-1] 
                Loc += len(ascii_data)
                
            
        elif line[1] == 'RESB':
            Loc += int(line[2]) *1

        elif line[1] == 'RESW':
            Loc += int(line[2]) * 3

        if line[0] == 'END':
            break
    
inpFile.close()
outFile.close()
