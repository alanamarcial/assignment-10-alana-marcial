import sys

def caesar_cipher():
    # 1. Accept shift amount from command line
    if len(sys.argv) < 2:
        return
    shift = int(sys.argv[1])
    
    encoded_chars = []
    
    # 2. Read message from Stdin
    for line in sys.stdin:
        # 3. Convert to uppercase
        upper_line = line.upper()
        
        for char in upper_line:
            # 4. Only handle letters A-Z; discard everything else
            if 'A' <= char <= 'Z':
                # Perform the shift
                # (ord(char) - 65) sets A=0, B=1, etc.
                shifted_char = chr((ord(char) - 65 + shift) % 26 + 65)
                encoded_chars.append(shifted_char)

    # 5. Print in blocks of 5, 10 blocks per line
    output = ""
    block_count = 0
    
    for i in range(len(encoded_chars)):
        output += encoded_chars[i]
        
        # Every 5 chars, add a space (end of a block)
        if (i + 1) % 5 == 0 and (i + 1) != len(encoded_chars):
            block_count += 1
            # Every 10 blocks (50 chars), add a newline
            if block_count % 10 == 0:
                output += "\n"
            else:
                output += " "
                
    print(output.strip())

if __name__ == "__main__":
    caesar_cipher()