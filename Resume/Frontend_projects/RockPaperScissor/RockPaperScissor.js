let response = document.getElementById("result");

let choices = ["Rock", "Paper", "Scissor"]

function playGame(Choice) {

    let userChoice = Choice;

    let randomIndex = Math.floor(Math.random() * 3);

    let computerChoice = choices[randomIndex];

    let userScore = document.getElementById("userScore");
    let computerScore = document.getElementById("computerScore");
    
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

    document.getElementById("displayComputer").style.marginTop = "150px";
    document.getElementById("displayUser").style.marginTop = "150px";
    document.getElementById("displayComputer").style.paddingLeft = "200px";
    document.getElementById("displayUser").style.paddingLeft = "200px";

    if (userChoice == "Rock"){
        if (computerChoice == "Rock"){
            response.textContent = "It's a Draw";
        }
        else if (computerChoice == "Paper"){
            response.textContent = "You Lose";
            computerScore.textContent = Number(computerScore.textContent) + 1;
        }
        else{
            response.textContent = "You Won";
            userScore.textContent = Number(userScore.textContent) + 1;
        }
    }
    else if (userChoice == "Paper"){
        if (computerChoice == "Rock"){
            response.textContent = "You Won";
            userScore.textContent = Number(userScore.textContent) + 1;
        }
        else if (computerChoice == "Paper"){
            response.textContent = "It's a Draw";
        }
        else{
            response.textContent = "You Lose";
            computerScore.textContent = Number(computerScore.textContent) + 1;
        }
    }
    else if (userChoice == "Scissor"){
        if (computerChoice == "Rock"){
            response.textContent = "You Lose";
            computerScore.textContent = Number(computerScore.textContent) + 1;
        }
        else if (computerChoice == "Paper"){
            response.textContent = "You Won";
            userScore.textContent = Number(userScore.textContent) + 1;
        }
        else{
            response.textContent = "It's a Draw";
        }
    }

    document.getElementById("playAgainBtn").style.display = "block";
    document.getElementById("reset").style.display = "block";
}

const originalComputerHTML = document.getElementById("displayComputer").innerHTML;
const originalUserHTML = document.getElementById("displayUser").innerHTML;

function playAgain() {

    document.getElementById("displayComputer").innerHTML = originalComputerHTML;
    document.getElementById("displayUser").innerHTML = originalUserHTML;

    document.getElementById("displayComputer").style.marginTop = "0px";
    document.getElementById("displayUser").style.marginTop = "0px";

    document.getElementById("img").style.paddingLeft = "0px";
    document.getElementById("img").style.paddingLeft = "0px";

    document.getElementById("result").textContent = "";
    document.getElementById("playAgainBtn").style.display = "none";
    document.getElementById("reset").style.display = "none";
}

function reset() {

    document.getElementById("displayComputer").innerHTML = originalComputerHTML;
    document.getElementById("displayUser").innerHTML = originalUserHTML;

    document.getElementById("displayComputer").style.marginTop = "0px";
    document.getElementById("displayUser").style.marginTop = "0px";
    document.getElementById("displayComputer").style.paddingLeft = "0px";
    document.getElementById("displayUser").style.paddingLeft = "0px";

    document.getElementById("computerScore").textContent = "0";
    document.getElementById("userScore").textContent = "0";

    document.getElementById("result").textContent = "";
    document.getElementById("playAgainBtn").style.display = "none";
    document.getElementById("reset").style.display = "none";
}