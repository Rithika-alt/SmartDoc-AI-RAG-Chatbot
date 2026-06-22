import {useState} from "react";
import axios from "axios";


function Chat(){


const [question,setQuestion]=useState("");
const [messages,setMessages]=useState([]);



async function sendMessage(){


if(!question)
return;


setMessages([
...messages,
{
user:true,
text:question
}
])


const res =
await axios.post(
"http://127.0.0.1:8000/chat",
{
question:question
}
)



setMessages(prev=>[
...prev,
{
user:false,
text:res.data.answer
}
])


setQuestion("");

}



return (

<div className="chat">


<div className="messages">


{
messages.map((m,i)=>(

<div
key={i}
className={
m.user?
"user":
"bot"
}
>

{m.text}

</div>

))

}


</div>



<input

value={question}

onChange={
e=>setQuestion(e.target.value)
}

placeholder="Ask your document..."

 />


<button onClick={sendMessage}>
Send
</button>


</div>

)

}


export default Chat;