#!/usr/bin/env python3

'''
redis를 쓸려면 로그인을 만들어야함
            v
  server에 id 추가           
            v
       client에 검증
            v
redis에 그 아이디가 쳤었던 텍스트 저장
            v
'''

import socketio
import threading
import sys

# Socket.IO 클라이언트 인스턴스 생성
sio = socketio.Client()

@ sio.event
def connect():
    print("[서버에 연결됨]")
    prompt()

@ sio.event
def disconnect():
    print("[서버 연결 끊김]")
    sys.exit()

@ sio.on('user_joined')
def on_user_joined(msg):
    print(f"\n{msg}")
    prompt()

@ sio.on('user_left')
def on_user_left(msg):
    print(f"\n{msg}")
    prompt()

@ sio.on('message')
def on_message(data):
    print(f"\n[{data['from']}] {data['msg']}")
    prompt()

@ sio.on('login')
def on_login(data):
    print(f"{data['msg'].decode('utf-8')}")
    prompt()

def prompt():
    """프롬프트 표시"""
    sys.stdout.write('> ')
    sys.stdout.flush()

def send_loop():
    """사용자 입력을 서버로 전송"""
    msg = input("enter your id >").rstrip('\n')
    sio.emit('signup_or_signin', {'id':msg})

    while True:
        try:
            msg = sys.stdin.readline().rstrip('\n')
            if msg.lower() in ('exit', 'quit'):
                sio.disconnect()
                break
            sio.send(msg)
        except (KeyboardInterrupt, SystemExit):
            sio.disconnect()
            break

if __name__ == '__main__':
    SERVER_URL = 'http://127.0.0.1:5001'
    sio.connect(SERVER_URL)
    # 입력 루프를 별도 스레드로
    threading.Thread(target=send_loop, daemon=True).start()
    # 메인 스레드는 이벤트 루프 유지
    sio.wait()
