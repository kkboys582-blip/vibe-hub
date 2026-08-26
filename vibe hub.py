from flask import Flask, render_template_string
from flask_socketio import SocketIO, emit
import random

app = Flask(__name__)
app.config['SECRET_KEY'] = 'vibe-hub-final'
socketio = SocketIO(app, cors_allowed_origins="*")

otp_store = {}

def get_vibe_ai_reply(q):
    q = q.lower()
    if "hi" in q or "hello" in q: return "Heyyy! ✨ Welcome to VIBE HUB! Your vibe, your hub! How can I help you today? 💫"
    if "python" in q: return "Python is pure vibe ✨ Easy + Powerful! We built VIBE HUB with Flask! Want to learn?"
    if "code" in q: return "Coding is vibe! 💻 VIBE HUB uses Python + SocketIO + HTML! Let's build together!"
    if "love" in q: return "Love is best vibe ✨ Be real, be kind, your vibe attracts your tribe!"
    return f"You said: '{q}' ✨ That's a cool vibe! At VIBE HUB we keep vibes real! Tell me more! 💫"

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>VIBE HUB ✨</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{margin:0; background:#000; color:white; font-family:Arial; display:flex; justify-content:center; align-items:center; height:100vh;}
.card{background:#111; border-radius:22px; border:2px solid #a855f7; width:420px; overflow:hidden; box-shadow:0 0 50px #a855f744;}
.login{padding:30px; text-align:center;}
.login h1{letter-spacing:3px; background:linear-gradient(90deg,#a855f7,#ec4899); -webkit-background-clip:text; -webkit-text-fill-color:transparent; font-size:32px;}
input{width:90%; padding:12px; margin:8px 0; border-radius:12px; border:none; background:#222; color:white; outline:none;}
button{width:95%; background:linear-gradient(90deg,#a855f7,#ec4899); border:none; padding:13px; border-radius:12px; font-weight:bold; cursor:pointer; margin-top:8px; color:white; font-size:15px;}
.google{background:white; color:black;}
.hidden{display:none;}
.app{display:flex; height:600px;}
.sidebar{width:70px; background:#1a1a1a; display:flex; flex-direction:column; align-items:center; padding:15px 0; gap:25px; border-right:1px solid #333;}
.icon{font-size:24px; cursor:pointer; padding:10px; border-radius:12px; transition:0.3s;}
.icon.active{background:linear-gradient(135deg,#a855f7,#ec4899); transform:scale(1.15);}
.main{flex:1; display:flex; flex-direction:column;}
.top{padding:15px; background:#1f1f1f; border-bottom:1px solid #333; font-weight:bold; display:flex; justify-content:space-between; color:#ec4899;}
.content{flex:1; overflow-y:auto; padding:10px; background:#0a0a0a;}
.chat-item,.status-item,.call-item{padding:12px; background:#1a1a1a; margin:6px 0; border-radius:12px; cursor:pointer; display:flex; align-items:center; gap:10px;}
.avatar{width:40px; height:40px; background:linear-gradient(135deg,#a855f7,#ec4899); border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:bold;}
.reel{height:380px; background:linear-gradient(180deg,#1a1a1a,#000); margin:12px 0; border-radius:18px; display:flex; align-items:center; justify-content:center; flex-direction:column; border:1px solid #333; padding:15px; text-align:center;}
.msg{background:#222; padding:8px 12px; border-radius:12px; margin:6px 0; max-width:80%;}
.msg.ai{border-left:3px solid #a855f7; background:#a855f722;}
#messages{height:300px; overflow-y:auto; display:flex; flex-direction:column;}
.input-area{display:flex; gap:5px; padding:10px; background:#1a1a1a;}
.input-area input{flex:1;}
</style>
</head>
<body>

<div id="loginCard" class="card login">
<div style="font-size:55px;">✨</div>
<h1>VIBE HUB</h1>
<p style="color:#a855f7; font-size:11px; letter-spacing:2px;">YOUR VIBE • YOUR HUB • YOUR WORLD</p>
<div id="step1">
<input id="name" placeholder="Your Name">
<input id="phone" placeholder="Phone Number">
<button onclick="sendOTP()">GET OTP ✨</button>
<div style="margin:10px; color:#555; font-size:12px;">--- OR ---</div>
<button class="google" onclick="googleLogin()">🔵 Login with Google</button>
</div>
<div id="step2" class="hidden">
<p style="color:#a855f7;">OTP sent! Check Popup & Terminal</p>
<input id="otp" placeholder="Enter OTP">
<button onclick="verifyOTP()">ENTER VIBE HUB ✨</button>
</div>
</div>

<div id="appCard" class="card hidden">
<div class="app">
<div class="sidebar">
<div class="icon active" onclick="showTab('chats',this)" title="Chats">💬</div>
<div class="icon" onclick="showTab('status',this)" title="Status">⭕</div>
<div class="icon" onclick="showTab('calls',this)" title="Calls">📞</div>
<div class="icon" onclick="showTab('reels',this)" title="Reels">🎬</div>
<div class="icon" onclick="showTab('vibeai',this)" title="VIBE AI">✨</div>
</div>
<div class="main">
<div class="top"><span id="topTitle">VIBE HUB - Chats</span><span id="userShow"></span></div>
<div class="content">
<div id="tab-chats">
<div class="chat-item" onclick="openChat('Aarav')"><div class="avatar">A</div><div><b>Aarav</b><br><small>Yo check VIBE HUB reels! 🔥</small></div></div>
<div class="chat-item" onclick="openChat('Sneha')"><div class="avatar" style="background:linear-gradient(135deg,#ec4899,#f59e0b);">S</div><div><b>Sneha</b><br><small>VIBE HUB is so aesthetic ✨</small></div></div>
<div class="chat-item" onclick="openChat('Rahul')"><div class="avatar">R</div><div><b>Rahul</b><br><small>Seen your status 😍</small></div></div>
<div class="chat-item" onclick="openChat('VIBE AI')"><div class="avatar" style="background:white; color:#a855f7;">AI</div><div><b>VIBE AI ✨</b><br><small>Your vibe assistant!</small></div></div>
</div>
<div id="tab-status" class="hidden">
<div class="status-item"><div class="avatar">A</div><div><b>Aarav • VIBE HUB</b><br><small>2 min ago - Gym vibe 💪</small></div></div>
<div class="status-item"><div class="avatar" style="background:linear-gradient(135deg,#ec4899,#f59e0b);">S</div><div><b>Sneha • VIBE HUB</b><br><small>Coffee vibe ☕✨</small></div></div>
</div>
<div id="tab-calls" class="hidden">
<div class="call-item"><div class="avatar">A</div><div><b>Aarav</b><br><small>📞 Outgoing - Today 2:30 PM • VIBE HUB</small></div></div>
<div class="call-item"><div class="avatar" style="background:linear-gradient(135deg,#ec4899,#f59e0b);">S</div><div><b>Sneha</b><br><small>📹 Video - Today 11:00 AM</small></div></div>
</div>
<div id="tab-reels" class="hidden">
<div class="reel"><div style="font-size:50px;">✨</div><h3 style="color:#a855f7;">VIBE HUB REEL #1</h3><p>Welcome to VIBE HUB - Your Vibe, Your Hub!</p><small>❤️ 15K • VIBE HUB Official</small></div>
<div class="reel"><div style="font-size:50px;">🌸</div><h3 style="color:#ec4899;">AESTHETIC VIBE</h3><p>Pinterest girl vibes at VIBE HUB ✨</p><small>❤️ 52K • VIBE HUB</small></div>
<div class="reel"><div style="font-size:50px;">🔥</div><h3 style="color:#a855f7;">TRENDING VIBE</h3><p>Trending now on VIBE HUB!</p><small>❤️ 10K • VIBE HUB</small></div>
</div>
<div id="tab-vibeai" class="hidden">
<div id="messages"></div>
<div class="input-area"><input id="msg" placeholder="Ask VIBE AI anything..."><button onclick="sendMsg()" style="width:70px;">SEND</button></div>
</div>
</div>
</div>
</div>
</div>

<script src="https://cdn.socket.io/4.5.4/socket.io.min.js"></script>
<script>
const socket = io();
let currentUser = "";
function sendOTP(){
 let n=document.getElementById('name').value, p=document.getElementById('phone').value;
 if(!n||!p){alert('Enter Name & Phone!');return;}
 currentUser=n;
 socket.emit('send_otp',{phone:p});
 document.getElementById('step1').classList.add('hidden');
 document.getElementById('step2').classList.remove('hidden');
}
function verifyOTP(){ socket.emit('verify_otp',{phone:document.getElementById('phone').value, otp:document.getElementById('otp').value, name:currentUser}); }
function googleLogin(){ currentUser=document.getElementById('name').value||"Vibe User"; socket.emit('google_login',{name:currentUser}); }
socket.on('otp_sent', d=> alert('VIBE HUB OTP: '+d.otp));
socket.on('otp_success', d=> enterApp(d.name));
socket.on('google_success', d=> enterApp(d.name));
socket.on('otp_fail', ()=> alert('Wrong OTP!'));
function enterApp(name){
 document.getElementById('loginCard').classList.add('hidden');
 document.getElementById('appCard').classList.remove('hidden');
 document.getElementById('userShow').innerText=name;
 currentUser=name;
 let div=document.createElement('div');
 div.className='msg ai';
 div.innerHTML='<b>VIBE AI ✨:</b> Hey '+name+'! Welcome to VIBE HUB! 💫 Your one hub for Chats, Status, Calls, Reels & AI! Your vibe starts now!';
 document.getElementById('messages').appendChild(div);
}
function showTab(tab,el){
 document.querySelectorAll('.icon').forEach(i=>i.classList.remove('active'));
 el.classList.add('active');
 document.getElementById('topTitle').innerText='VIBE HUB - ' + tab.toUpperCase();
 ['chats','status','calls','reels','vibeai'].forEach(t=>{ document.getElementById('tab-'+t).classList.add('hidden'); });
 document.getElementById('tab-'+tab).classList.remove('hidden');
}
function openChat(name){ showTab('vibeai', document.querySelectorAll('.icon')[4]); document.querySelectorAll('.icon').forEach(i=>i.classList.remove('active')); document.querySelectorAll('.icon')[4].classList.add('active'); }
socket.on('message', data=>{
 let div=document.createElement('div');
 div.className=data.isAI?'msg ai':'msg';
 div.innerHTML='<b>'+data.user+':</b> '+data.text;
 document.getElementById('messages').appendChild(div);
 document.getElementById('messages').scrollTop=99999;
});
function sendMsg(){
 let inp=document.getElementById('msg');
 if(!inp.value) return;
 socket.emit('user_message',{user:currentUser, text:inp.value});
 inp.value='';
}
</script>
</body>
</html>
"""

@app.route('/')
def home(): return render_template_string(HTML)

@socketio.on('send_otp')
def send_otp(data):
    otp=str(random.randint(100000,999999))
    otp_store[data['phone']]=otp
    print(f"VIBE HUB OTP FOR {data['phone']}: {otp}")
    emit('otp_sent',{'otp':otp})

@socketio.on('verify_otp')
def verify_otp(data):
    if otp_store.get(data['phone'])==data['otp']: emit('otp_success',{'name':data['name']})
    else: emit('otp_fail')

@socketio.on('google_login')
def google_login(data): emit('google_success',{'name':data['name']})

@socketio.on('user_message')
def handle_msg(data):
    emit('message',{'user':data['user'],'text':data['text'],'isAI':False}, broadcast=True)
    reply=get_vibe_ai_reply(data['text'])
    emit('message',{'user':'VIBE AI','text':reply,'isAI':True}, broadcast=True)

if __name__=='__main__':
    print("✨ VIBE HUB LIVE -> http://localhost:5000")
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)