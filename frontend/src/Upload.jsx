import axios from "axios";


function Upload(){


async function upload(e){


let file=e.target.files[0];


let form=new FormData();

form.append(
"file",
file
);


await axios.post(
"http://127.0.0.1:8000/upload",
form
);


alert(
"Document uploaded!"
)


}



return (

<div>


<h3>
Upload Document
</h3>


<input
type="file"
onChange={upload}
/>


</div>

)

}


export default Upload;