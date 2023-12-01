from PassOne import opcode
from PassOne import SYMTAB
from PassOne import length

inFile = open('intermediate_file.txt', 'r')
outFile = open('outfile.txt', 'w')
firstLine = inFile.readline()
print(firstLine)
firstLineList = firstLine.strip().split()
startAddress=0
if(firstLineList[1] == "START"):
    print(2)
    startAddress = firstLineList[2]
    nameFirst = firstLineList[1]
    print("H^"+ nameFirst + '^' +str(startAddress).zfill(6) +'^'+str(hex(length)[2:]).zfill(6) )
    Header = "H^"+ nameFirst + '^' +str(startAddress).zfill(6) +'^'+str(hex(length)[2:]).zfill(6) 
    outFile.write(Header + '\n')
index=startAddress
loop_size=0
line_code=""
addLine= str(startAddress).zfill(6)
newLineStarted = True
for n in inFile.readlines():
    
        
    object_code=""
    length=0
    operand=""
    line = n.strip().split()
    needNewLine = False
    curSize=0
    
    if(line[2]!="END"):
        if(newLineStarted):
            #print(index)
            index = line[0]
            newLineStarted = False
        if line[2] in opcode:
            operand = "0"
            x_exist = False
            loop_size+=6
            if len(line)>3 :
                if(line[3].endswith(",X")):
                    x_exist=True
                    line[3] = line[3][:-2]
                if line[3] in SYMTAB:
                    #print(line[3])
                    operand = SYMTAB[line[3]]
                    #print(str(operand))
                    
                else:
                    operand = "0"
                if(x_exist):
                    #print(hex(int(str(operand),16) | 0x8000))
                    operand = hex(int(str(operand),16) | 0x8000)[2:]
            curSize=6
            object_code+="^"+opcode[line[2]].zfill(2)+operand.zfill(4)
        elif line[2] =='BYTE' :
            contentLine = line[3][2:-1]
            
            if(line[3].startswith("X")):
                object_code+="^"+contentLine
                loop_size+=len(contentLine)
            elif(line[3].startswith("C")):
                #print(contentLine,contentLine.encode('utf-8').hex())
                tempHex=contentLine.encode('utf-8').hex()
                object_code+="^"+tempHex
                loop_size+=len(tempHex)
            curSize=len(object_code)-1
        elif line[2]=='WORD':
            loop_size+=6
            #print(line[3])
            object_code+="^"+str(hex(int(line[3]))[2:]).zfill(6)
            curSize=6
        else:
            needNewLine = True
        
        #print(object_code, line,loop_size,curSize )
        if loop_size <=60 and not(needNewLine):
            line_code+=object_code
        else:
            if(loop_size > 0):
                loop_size-curSize
                #print((loop_size-curSize)//2)
                print(f'T^{str(addLine).zfill(6)}^{hex((loop_size-curSize)//2)[2:].zfill(2)}{line_code}\n')
                TextRecord = 'T^'+str(addLine).zfill(6)+'^'+hex((loop_size-curSize)//2)[2:].zfill(2)+ line_code
                outFile.write(TextRecord + '\n')
                addLine = line[0]
                loop_size = curSize
                line_code=object_code
                newLineStarted = True
TextRecord = 'T^'+str(addLine).zfill(6)+'^'+hex((loop_size-curSize)//2)[2:].zfill(2)+ line_code
outFile.write(TextRecord + '\n')
print(f'T^{str(addLine).zfill(6)}^{hex((loop_size-curSize)//2)[2:].zfill(2)}{line_code}\n')
End = 'E^'+str(startAddress).zfill(6)
outFile.write(End + '\n')
print(f'E^{str(startAddress).zfill(6)}\n')
outFile.close()

