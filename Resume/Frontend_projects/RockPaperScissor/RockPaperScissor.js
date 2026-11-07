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

    document.getElementById("displayComputer").textContent = "Computer";
    document.getElementById("computerChoice").textContent = computerChoice;
    document.getElementById("userImage").style.display = "block";

    document.getElementById("displayUser").textContent = "User";
    document.getElementById("userChoice").textContent = userChoice;
    document.getElementById("computerImage").style.display = "block";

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