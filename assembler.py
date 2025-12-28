import sys
from symboltable import SymbolTable
from parser import Parser
def main():
    if len(sys.argv) !=2:
        sys.exit("Not enough arguments")
    if not sys.argv[1].endswith('.asm'):
        sys.exit("Invalid file type")
    input_file = sys.argv[1]
    assembler = HackAssembler()
    
    assembler.assemble(input_file)  
    
class HackAssembler:
    def __init__(self):
        self.variable_address = 16
        self.symbol_table = SymbolTable()
        self.parser = Parser()

    def get_address(self,line):
        value = line[1:]
        if value.isdigit():
            return int(value)
        address = self.symbol_table.get_address(value)
        if address < 0:
            self.symbol_table.set_address(value,self.variable_address)
            address = self.variable_address
            self.variable_address += 1
        return address
    
    def get_output_filename(self, input_filename):
        return input_filename.replace('.asm', '.hack')

    def assemble_1(self, input_file):
    #cleaning the file and finding locations of labels
        cleaned_file = []
        rom_address = 0
        for line in input_file:
            formatted_line = self.parser.format_line(line)
            if formatted_line :
                instruction_type = self.parser.instruction_type(formatted_line)
                if instruction_type == self.parser.RE_L_INSTRUCTION:
                    self.symbol_table.set_address(formatted_line[1:-1], rom_address)
                else:
                    cleaned_file.append(formatted_line)
                    rom_address += 1
        return cleaned_file
    
    def assemble_2(self, cleaned_file, output_file):
    #Generating binary code
        with open(output_file, 'w', encoding='utf-8') as hack:
            for line in cleaned_file:
                instruction_type = self.parser.instruction_type(line)
                if instruction_type == self.parser.A_INSTRUCTION:
                    address = self.get_address(line)
                    assembled_line = self.parser.a_instruction(address)
                elif instruction_type == self.parser.C_INSTRUCTION:
                    assembled_line = self.parser.c_instruction(line)
                hack.write(assembled_line + '\n')

    def assemble(self, input_file):
        hack_file = self.get_output_filename(input_file)
        with open(input_file, 'r', encoding='utf-8') as asm:
            cleaned_file = self.assemble_1(asm)
            self.assemble_2(cleaned_file, hack_file)
                
if __name__ == "__main__":
    main()