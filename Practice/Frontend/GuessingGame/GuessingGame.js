let response = document.getElementById("result");

let inputNumber = document.getElementById("inputBox");

let number = Math.ceil(Math.random() * 100);

inputNumber.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        check();
    }
});

function check(){
    let userNumber = parseInt(inputNumber.value);

    if ((userNumber > 0) && (userNumber <= 100)){
        if (userNumber > number){
            response.textContent = "Higher Number";
            response.style.backgroundColor = "red";
            response.style.color = "white";
        }
        else if (userNumber < number){
            response.textContent = "Lowest Number";
            response.style.backgroundColor = "red";
            response.style.color = "white";
        }
        else{
            response.textContent = "Congrats";
            response.style.backgroundColor = "green";
            response.style.color = "white";
        }
    }
    else{
        response.textContent = "Wrong Input";
        response.style.backgroundColor = "black";
        response.style.color = "red";
    }
}