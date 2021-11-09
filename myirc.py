#!/usr/bin/env python3
# --coding-- utf-8

# Date: 2021.11.05
# Author: Kai.Liang
# Send Works on Kernel channel automatively.

import socket
import os
import time

my_nick = "kliang"
channel_name = "kernel"

def get_msg():
    try:
        f = open('latest.txt', 'r')
        return f.readlines()
    except:
        print("There is not latest.txt file, will use templete!!!")
        return ["Working: Continue testing on CD release and LTS21 release. Blocker: None. Over"]

def parsemsg(s):
    """Breaks a message from an IRC server into its prefix, command, and arguments.
    """
    prefix = ''
    trailing = []
    if not s:
       raise IRCBadMessage("Empty line.")
    if s[0] == ':':
        prefix, s = s[1:].split(' ', 1)
    if s.find(' :') != -1:
        s, trailing = s.split(' :', 1)
        args = s.split()
        args.append(trailing)
    else:
        args = s.split()
    command = args.pop(0)
    return prefix, command, args

def send_msg():
    irc_host = "ala-irc2.wrs.com"
    irc_port = 6666
    irc_chan = "#{}".format(channel_name) #,#tuna
    
    bot_name = my_nick + "1"
    usr_name = my_nick + "1"
    ral_name = my_nick + "1"

    irc_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    irc_sock.connect((irc_host, irc_port))

    irc_sock.send(("NICK " + bot_name + "\r\n").encode())
    irc_sock.send(("USER " + bot_name + " " + bot_name + " " + usr_name + " :" + ral_name + "\r\n").encode())
    irc_sock.send(("JOIN " + irc_chan + "\r\n").encode())

    while True:
        data = irc_sock.makefile(encoding='utf-8')
        for line in data:
            if(line.startswith("PING")):
                irc_sock.send(line.replace("PING", "PONG").encode())
            else:
                recv_msg = parsemsg(line.encode('utf-8').decode())
                #print(recv_msg)
                #print(recv_msg[2])
                if len(recv_msg[2]) == 2 and recv_msg[2][1].startswith(my_nick[:-1]):
                    if recv_msg[2][0].startswith(my_nick):
                        my_txt = get_msg()
                        for line in my_txt:
                            time.sleep(1)
                            irc_sock.send(("PRIVMSG " + my_nick + " :" + line + "\r\n").encode())
                    if recv_msg[2][0].startswith("#kernel"):
                        my_txt = get_msg()
                        for line in my_txt:
                            time.sleep(1)
                            irc_sock.send(("PRIVMSG " + irc_chan +  " :" + line + "\r\n").encode())


if __name__ == "__main__":
    send_msg()
