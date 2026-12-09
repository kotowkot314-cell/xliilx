#include <stdio.h>
#include <string.h>
#include <arpa/inet.h>
#include <sys/socket.h>
#include <unistd.h>

int main(int argc, char **argv) {
    if (argc < 2) { printf("usage: scan <ip>\n"); return 1; }
    int ports[] = {21,22,23,25,53,80,110,143,443,445,3306,3389,8080,8443};
    int n = sizeof(ports)/sizeof(ports[0]);
    for (int i = 0; i < n; i++) {
        int s = socket(AF_INET, SOCK_STREAM, 0);
        struct sockaddr_in a = {0};
        a.sin_family = AF_INET;
        a.sin_port = htons(ports[i]);
        inet_pton(AF_INET, argv[1], &a.sin_addr);
        struct timeval tv = {1,0};
        setsockopt(s, SOL_SOCKET, SO_SNDTIMEO, &tv, sizeof(tv));
        if (connect(s, (struct sockaddr*)&a, sizeof(a)) == 0)
            printf("[+] %d\n", ports[i]);
        close(s);
    }
    return 0;
}