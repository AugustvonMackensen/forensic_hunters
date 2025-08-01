#include <stdio.h>
#include <stdlib.h>

void hexdump(const char *file_path){
    FILE *file = fopen(file_path, "rb");
    if(!file){
        perror("Error Opening file");
        return;
    }

    unsigned char buffer[16];
    size_t bytesRead;

    while((bytesRead = fread(buffer, 1, sizeof(buffer), file)) >0){
        for(size_t i =0; i < bytesRead; i++){
            print("%02x ", buffer[i]);
        }
        print("\n")
    }
    fclose(file);

}
    
