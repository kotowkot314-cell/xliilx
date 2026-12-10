#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <sstream>
#include <cstring>
#include <unistd.h>
#include <sys/socket.h>
#include <netdb.h>
#include <arpa/inet.h>

struct Url {
    std::string raw;
    std::string scheme;
    std::string host;
    std::string path;
    int port;
};

bool parse_url(const std::string& s, Url& u) {
    u.raw = s;
    u.port = 80;
    std::string rest;

    if (s.rfind("https://", 0) == 0) {
        u.scheme = "https";
        u.port = 443;
        rest = s.substr(8);
    } else if (s.rfind("http://", 0) == 0) {
        u.scheme = "http";
        rest = s.substr(7);
    } else {
        u.scheme = "http";
        rest = s;
    }

    size_t slash = rest.find('/');
    if (slash == std::string::npos) {
        u.host = rest;
        u.path = "/";
    } else {
        u.host = rest.substr(0, slash);
        u.path = rest.substr(slash);
    }

    size_t colon = u.host.find(':');
    if (colon != std::string::npos) {
        try { u.port = std::stoi(u.host.substr(colon + 1)); } catch (...) { return false; }
        u.host = u.host.substr(0, colon);
    }
    return !u.host.empty();
}

int connect_to(const std::string& host, int port) {
    struct addrinfo hints{}, *res = nullptr;
    hints.ai_family = AF_UNSPEC;
    hints.ai_socktype = SOCK_STREAM;

    std::string p = std::to_string(port);
    if (getaddrinfo(host.c_str(), p.c_str(), &hints, &res) != 0) return -1;

    int fd = -1;
    for (auto* r = res; r; r = r->ai_next) {
        fd = socket(r->ai_family, r->ai_socktype, r->ai_protocol);
        if (fd < 0) continue;
        struct timeval tv{5, 0};
        setsockopt(fd, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof(tv));
        setsockopt(fd, SOL_SOCKET, SO_SNDTIMEO, &tv, sizeof(tv));
        if (connect(fd, r->ai_addr, r->ai_addrlen) == 0) break;
        close(fd);
        fd = -1;
    }
    freeaddrinfo(res);
    return fd;
}

std::string http_request(const Url& u) {
    int fd = connect_to(u.host, u.port);
    if (fd < 0) return "CONNECT_FAIL";

    std::ostringstream req;
    req << "GET " << u.path << " HTTP/1.1\r\n"
        << "Host: " << u.host << "\r\n"
        << "User-Agent: LINUxliilx/1.0\r\n"
        << "Connection: close\r\n\r\n";
    std::string r = req.str();
    send(fd, r.c_str(), r.size(), 0);

    char buf[4096];
    std::string resp;
    ssize_t n;
    while ((n = recv(fd, buf, sizeof(buf) - 1, 0)) > 0) {
        buf[n] = '\0';
        resp += buf;
        if (resp.size() > 8192) break;
    }
    close(fd);
    return resp;
}

void report(const Url& u) {
    std::string resp = http_request(u);
    if (resp == "CONNECT_FAIL") {
        std::cout << "[✗] " << u.raw << " — соединение не удалось\n";
        return;
    }

    std::istringstream ss(resp);
    std::string line;
    std::getline(ss, line);
    if (!line.empty() && line.back() == '\r') line.pop_back();

    int code = 0;
    size_t sp1 = line.find(' ');
    if (sp1 != std::string::npos) {
        size_t sp2 = line.find(' ', sp1 + 1);
        std::string c = line.substr(sp1 + 1, sp2 - sp1 - 1);
        try { code = std::stoi(c); } catch (...) {}
    }

    std::string tag;
    if (code >= 200 && code < 300) tag = "[✓] OK";
    else if (code >= 300 && code < 400) tag = "[→] REDIRECT";
    else if (code == 404) tag = "[✗] NOT FOUND";
    else if (code >= 400 && code < 500) tag = "[✗] CLIENT ERROR";
    else if (code >= 500) tag = "[✗] SERVER ERROR";
    else tag = "[?] UNKNOWN";

    std::cout << tag << " " << code << " — " << u.raw << "\n";
    if (code >= 400) {
        std::string body;
        bool in_body = false;
        std::string l;
        while (std::getline(ss, l)) {
            if (in_body) body += l + "\n";
            else if (l == "\r" || l.empty()) in_body = true;
        }
        size_t pos = body.find("<title>");
        if (pos != std::string::npos) {
            size_t end = body.find("</title>", pos);
            if (end != std::string::npos)
                std::cout << "    title: " << body.substr(pos + 7, end - pos - 7) << "\n";
        }
    }
}

int main(int argc, char** argv) {
    std::vector<std::string> urls;
    if (argc > 1) {
        for (int i = 1; i < argc; ++i) urls.emplace_back(argv[i]);
    } else {
        std::ifstream f("urls.txt");
        if (!f) {
            std::cerr << "usage: " << argv[0] << " <url1> <url2> ...\n"
                      << "   или создайте urls.txt со списком URL\n";
            return 1;
        }
        std::string line;
        while (std::getline(f, line)) {
            if (!line.empty() && line[0] != '#') urls.push_back(line);
        }
    }

    for (auto& s : urls) {
        Url u;
        if (!parse_url(s, u)) {
            std::cout << "[!] некорректный URL: " << s << "\n";
            continue;
        }
        report(u);
    }
    return 0;
}