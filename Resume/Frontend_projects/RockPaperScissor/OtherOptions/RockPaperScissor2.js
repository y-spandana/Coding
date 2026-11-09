let response = document.getElementById("result");

let inputBox = document.getElementById("inputBox");

inputBox.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        check();
    }
});

let choices = ["Rock", "Paper", "Scissor"]

function check(choice){
    let userChoice = choice || inputBox.value;

    let randomIndex = Math.floor(Math.random() * 3);

    let computerChoice = choices[randomIndex];

    document.getElementById("increasePadding").style.paddingTop = "30px";
    document.getElementById("displayComputer").style.marginTop = "150px";
    document.getElementById("displayUser").style.marginTop = "150px";
    
    document.getElementById("displayComputer").innerHTML = `
        <h3 class="color-style">${computerChoice}</h3>
        <img src="RockPaperScissorImages/${computerChoice}.jpg"
            class="img-styling">
    `;

    document.getElementById("displayUser").innerHTML = `
        <h3 class="color-style">${userChoice}</h3>
        <img src="RockPaperScissorImages/${userChoice}.jpg"
            class="img-styling">
    `;

    if (userChoice.trim().toLowerCase() == "rock"){
        document.getElementById("userImage").src = "Rock.jpg";
        if (computerChoice == "Rock"){
            response.textContent = "It's a Draw";
            document.getElementById("computerImage").src = "Rock.jpg";

        }
        else if (computerChoice == "Paper"){
            response.textContent = "You Lose";
            document.getElementById("computerImage").src = "Paper.jpg";
        }
        else{
            response.textContent = "You Won";
            document.getElementById("computerImage").src = "Scissor.jpg";
        }
    }
    else if (userChoice.trim().toLowerCase() == "paper"){
        document.getElementById("userImage").src = "Paper.jpg";
        if (computerChoice == "Rock"){
            response.textContent = "You Won";
            document.getElementById("computerImage").src = "Rock.jpg";
        }
        else if (computerChoice == "Paper"){
            response.textContent = "It's a Draw";
            document.getElementById("computerImage").src = "Paper.jpg";
        }
        else{
            response.textContent = "You Lose";
            document.getElementById("computerImage").src = "Scissor.jpg";
        }
    }
    else if (userChoice.trim().toLowerCase() == "scissor"){
        document.getElementById("userImage").src = "Scissor.jpg";
        if (computerChoice == "Rock"){
            response.textContent = "You Lose";
            document.getElementById("computerImage").src = "Rock.jpg";
        }
        else if (computerChoice == "Paper"){
            response.textContent = "You Won";
            document.getElementById("computerImage").src = "Paper.jpg";
        }
        else{
            response.textContent = "It's a Draw";
            document.getElementById("computerImage").src = "Scissor.jpg";
        }
    }
    else {
        response.textContent = "Wrong Input";
    }
}