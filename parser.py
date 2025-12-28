import re
from code import Code
class Parser():
    A_INSTRUCTION = 0
    C_INSTRUCTION = 1
    L_INSTRUCTION = 2

    #Comment and whitespace expression
    RE_TOREMOVE = r'(//.*|\s)'
    #Symbol and A expression
    RE_SYMBOL = r'[a-zA-Z_\$\.:][a-zA-Z0-9_\$\.:]*'
    RE_A_INSTRUCTION = re.compile(r'^@(\d*|' + RE_SYMBOL + ')$')
    #C_instruction expression
    R_DEST = r'(?:(A|D|M|MD|AD|AM|ADM)=)?'
    R_COMP = r'(0|1|-1|D|A|!D|!A|-D|-A|D\+1|A\+1|D\-1|A\-1|D\+A|D\-A|A\-D|D&A|D\|A|M|!M|-M|M\+1|M\-1|D\+M|D\-M|M\-D|D&M|D\|M)'
    R_JUMP = r'(?:;(JGT|JEQ|JGE|JLT|JNE|JLE|JMP))?'
    RE_C_INSTRUCTION = re.compile(r'^' + R_DEST + R_COMP + R_JUMP + r'$')
    #L_instruction expression
    RE_L_INSTRUCTION = re.compile(r'^\(' + RE_SYMBOL + r'\)$')

    def __init__(self):
        self.code = Code()

    def format_line(self, line):
        formatted_line = re.sub(self.RE_TOREMOVE, '', line)
        if len(formatted_line) > 0:
            return formatted_line
        return False
    
    def instruction_type(self, instruction):
        if re.match(self.RE_A_INSTRUCTION, instruction):
            return self.A_INSTRUCTION
        if re.match(self.RE_C_INSTRUCTION, instruction):
            return self.C_INSTRUCTION
        if re.match(self.RE_L_INSTRUCTION, instruction):
            return self.L_INSTRUCTION
        return None
    
    def a_instruction(self, address):
        return self.code.a_instruction(address)
    
    def c_instruction(self, instruction):
        dest = self._get_dest(instruction)
        comp = self._get_comp(instruction)
        jump = self._get_jump(instruction)
        return self.code.c_instruction(dest, comp, jump)
    def _get_dest(self, instruction):
        match = re.search(self.R_DEST, instruction)
        return match.group(1) if match and match.group(1) else ''
    def _get_comp(self, instruction):
        return instruction.split('=')[-1].split(';')[0]
    def _get_jump(self, instruction):
        if ';' in instruction:
            return instruction.split(';')[1]
        return ''