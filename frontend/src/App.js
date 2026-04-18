import React,{useState,useEffect} from 'react';
import axios from 'axios';

function App(){
const [books,setBooks]=useState([]);
const [q,setQ]=useState('');
const [ans,setAns]=useState('');

useEffect(()=>{
axios.get('http://127.0.0.1:8000/api/books/')
.then(r=>setBooks(r.data));
},[]);

const ask=()=>{
axios.post('http://127.0.0.1:8000/api/ask/',{question:q})
.then(r=>setAns(r.data.answer));
}

return(
<div style={{padding:'20px'}}>
<h1>📚 Book AI Platform</h1>

<h2>Books</h2>
{books.map((b,i)=>(
<div key={i} style={{border:'1px solid #ccc',margin:'10px',padding:'10px'}}>
<b>{b.title}</b><br/>
{b.description}
</div>
))}

<h2>Ask Question</h2>
<input value={q} onChange={e=>setQ(e.target.value)} />
<button onClick={ask}>Ask</button>

<p><b>Answer:</b> {ans}</p>
</div>
)
}
export default App;
