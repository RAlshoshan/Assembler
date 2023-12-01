opcode = {'STL': '14',
          'JSUB': '48',
          'RSUB': '4C',
          'LDA': '00',
          'COMP': '28',
          'JEQ': '30',
          'J' : '3C',
          'STA': '0c',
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
startAdd = Loc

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
length=Loc-startAdd
SYMTAB = {}
inpFile.close()
outFile.close()
input_file = open('intermediate_file.txt', 'r')
for n in input_file.readlines():
    Line = n.strip().split()
    if len(Line) >= 4 and Line[1] != '-' and Line[1] != 'START':
        SYMTAB[Line[1]] = Line[0]

input_file.close()
