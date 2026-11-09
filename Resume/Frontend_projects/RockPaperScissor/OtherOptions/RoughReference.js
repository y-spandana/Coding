let response = document.getElementById("result");

let inputBox = document.getElementById("inputBox");

let choices = ["Rock", "Paper", "Scissor"]

function playGame(Choice) {

    let userChoice = Choice;

    let randomIndex = Math.floor(Math.random() * 3);

    let computerChoice = choices[randomIndex];

    let userScore = document.getElementById("userScore");
    let computerScore = document.getElementById("computerScore");

    document.getElementById("increasePadding").style.paddingTop = "30px";
    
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
}

function playAgain() {

    document.getElementById("displayUser").innerHTML = `
        <div class="m-3">
            <h3 class="color-style">Rock</h3>
            <img src="RockPaperScissorImages/Rock.jpg"
                class="img-styling"
                onclick="playGame('Rock')">
        </div>

        <div class="m-3">
            <h3 class="color-style">Paper</h3>
            <img src="RockPaperScissorImages/Paper.jpg"
                class="img-styling"
                onclick="playGame('Paper')">
        </div>

        <div class="m-3">
            <h3 class="color-style">Scissor</h3>
            <img src="RockPaperScissorImages/Scissor.jpg"
                class="img-styling"
                onclick="playGame('Scissor')">
        </div>
    `;

    document.getElementById("displayComputer").innerHTML = `
        <div class="m-3">
            <h3 class="color-style">Rock</h3>
            <img src="RockPaperScissorImages/Rock.jpg"
                class="img-styling">
        </div>

        <div class="m-3">
            <h3 class="color-style">Paper</h3>
            <img src="RockPaperScissorImages/Paper.jpg"
                class="img-styling">
        </div>

        <div class="m-3">
            <h3 class="color-style">Scissor</h3>
            <img src="RockPaperScissorImages/Scissor.jpg"
                class="img-styling">
        </div>
    `;

    document.getElementById("result").textContent = "";
    document.getElementById("playAgainBtn").style.display = "none";
}