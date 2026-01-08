# Installation instructions
Install scapy: `pip install scapy`

# Program summary
On bottom, check if it's main script. If it is, parse arguments and handle given ports. 

Iterate through specified ports and send a TCP syn message to each port. If the port responds, we check which kind of TCP server it is.
My order of checking was based on the fact that TLS was more specific than TCP, and server initiated is more specific than HTTP which is more specific than generic servers. Thus, my specific ordering was
1. Server initiated TLS (check if response is sent when TCP socket is wrapped around TLS and requests without sending)
2. Server initiated TCP (check if response is sent when TCP socket requests without sending)
3. HTTPS (check if response is sent when TCP socket is wrapped around TLS and sends HTTP request)
4. HTTP (check if response is sent when TCP socket sends HTTP request)
5. Generic TLS (check if response is sent when TCP socket is wrapped around TLS and sends blank lines)
6. Generic TCP (check if response is sent when TCP socket sends blank lines)


# Outputs
└─# python tcpscan.py ftp.dlptest.com -p 21       
Host: ftp.dlptest.com:21
Type: (1) TCP server-initiated
Response: 220 Welcome to the DLP Test FTP Server


└─# python tcpscan.py imap.gmail.com -p 993
Host: imap.gmail.com:993
Type: (2) TLS server-initiated
Response: * OK Gimap ready for requests from 130.245.192.15 jb13mb121801984wmb

┌──(root㉿kali)-[/home/kali/CSE363HW2]
└─# python tcpscan.py example.com          
Host: example.com:80
Type: (3) HTTP server
Response: HTTP/1.0 400 Bad Request
Server: AkamaiGHost
Mime-Version: 1.0
Content-Type: text/html
Content-Length: 312
Expires: Mon, 31 Mar 2025 03:31:55 GMT
Date: Mon, 31 Mar 2025 03:31:55 GMT
Connection: close

<HTML><HEAD>
<TITLE>Invalid URL</TITLE>
</HEAD><BODY>
<H1>Invalid URL</H1>
The requested URL "&#91;no&#32;URL&#93;", is invalid.<p>
Reference&#32;&#35;9&#46;88f6d517&#46;1743391915&#46;e12d2ea5
<P>https&#58;&#47;&#47;errors&#46;edgesuite&#46;net&#47;9&#46;88f6d517&#46;1743391915&#46;e12d2ea5</P>
</BODY></HTML>


Host: example.com:443
Type: (4) HTTPS server
Response: HTTP/1.0 400 Bad Request
Server: AkamaiGHost
Mime-Version: 1.0
Content-Type: text/html
Content-Length: 312
Expires: Mon, 31 Mar 2025 03:32:08 GMT
Date: Mon, 31 Mar 2025 03:32:08 GMT
Connection: close

<HTML><HEAD>
<TITLE>Invalid URL</TITLE>
</HEAD><BODY>
<H1>Invalid URL</H1>
The requested URL "&#91;no&#32;URL&#93;", is invalid.<p>
Reference&#32;&#35;9&#46;86f6d517&#46;1743391928&#46;d39ea088
<P>https&#58;&#47;&#47;errors&#46;edgesuite&#46;net&#47;9&#46;86f6d517&#46;1743391928&#46;d39ea088</P>
</BODY></HTML>

(after setting up local server)
┌──(root㉿kali)-[/home/kali/CSE363HW2]
└─# python tcpscan.py 127.0.0.1 -p 1235
Host: 127.0.0.1:1235
Type: (5) Generic TCP server
Response: Hello world!

