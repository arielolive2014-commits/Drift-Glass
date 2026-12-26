// Puente entre el juego y Firebase (Google)
(()=>{if(!window.FB)return;
firebase.initializeApp(window.FB);
const auth=firebase.auth(),fs=firebase.firestore();
const user=new Promise(res=>{const off=auth.onAuthStateChanged(u=>{off();res(u)})});
const path=p=>p.replace(/^data\/users\//,'saves/');
const db={doc:p=>fs.doc(path(p)),collection:p=>fs.collection(p)};
const room=uid=>{const id=Math.random().toString(36).slice(2,12),col=fs.collection('presence'),me=col.doc(id);let data={},list=[],cb=null,last=0,timer=null;
 const write=()=>{timer=null;last=Date.now();return me.set({by:uid,t:last,data}).catch(()=>{})};
 const peers=()=>list.filter(q=>Date.now()-q.t<75000).map(q=>({peer:q.id,by:q.by,presence:q.data||{},sameTab:q.id==id,isMe:q.by==uid}));
 col.onSnapshot(s=>{list=s.docs.map(d=>({id:d.id,...d.data()}));cb&&cb(peers())},()=>{});
 setInterval(()=>{write();cb&&cb(peers())},30000);addEventListener('pagehide',()=>{me.delete()});
 return{peers,onPeers:f=>{cb=f;f(peers())},presence:async o=>{data={...data,...o};for(const k in data)if(data[k]===null)delete data[k];const wait=250-(Date.now()-last);if(wait<=0&&!timer)return write();timer||=setTimeout(write,Math.max(0,wait))}}};
window.claude={use:async n=>{const u=await user;if(!u)return null;if(n=='user')return{id:async()=>u.uid};if(n=='db')return db;if(n=='room')return room(u.uid);return null}};
window.gLogin=()=>auth.signInWithPopup(new firebase.auth.GoogleAuthProvider()).then(()=>location.reload()).catch(e=>alert('No se pudo entrar: '+e.message));
window.gLogout=()=>auth.signOut().then(()=>{localStorage.removeItem('derrape');location.reload()});
window.gUser=()=>auth.currentUser;
})();
