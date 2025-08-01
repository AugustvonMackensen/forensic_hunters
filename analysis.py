import mimetypes
import argparse
import sys
import os

# check file_infomation
def check_file_info(file: str):
    # show the file type
    print(f'{mimetypes.guess_file_type(file)}')

def hexdump(file: str):
    with open(file, 'rb') as f:
        data = f.read()
    
    def print_ascii(byte):
        return chr(byte) if 32 <= byte <= 126 else '.'
    
    offset = 0
    while offset < len(data):
        chunk = data[offset: offset + 16]
        hex_val = ''.join(f'{byte:02x}' for byte in chunk)
        ascii_values = ''.join(print_ascii(byte) for byte in chunk)
        print(f'{offset:08x} {hex_val:<48} |{ascii_values}|')
    
    
if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('-f', '--file',help='file')
    parser.add_argument('-i', '--info', help='get the summarized information from file')
    
    # parsing the args
    args = parser.parse_args()
    
    if args.file and args.info:
        check_file_info(args.file)
    else:
        raise ValueError('Missing required arguments: file and info must be provided.')
    