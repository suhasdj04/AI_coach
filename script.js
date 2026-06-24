let currentQuestion = "";

async function getQuestion(){

    const response =
    await fetch('/get_question');

    const data =
    await response.json();

    currentQuestion =
    data.question;

    document.getElementById('question').innerText =
    currentQuestion;
}

async function submitAnswer(){

    const answer =
    document.getElementById('answer').value;

    const response =
    await fetch('/evaluate',{
        method:'POST',
        headers:{
            'Content-Type':'application/json'
        },
        body:JSON.stringify({
            question:currentQuestion,
            answer:answer
        })
    });

    const data =
    await response.json();

    document.getElementById('result').innerText =
    data.feedback;
}