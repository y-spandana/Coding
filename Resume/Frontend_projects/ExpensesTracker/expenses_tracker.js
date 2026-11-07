function calculate() {
    let bill = document.getElementById("billAmount").value;
    let percentage = document.getElementById("percentageTip").value;
    if ((bill === "") || (percentage === "")) {
        document.getElementById("errorMessage").textContent = "Please Enter a Valid Input";
    } else {
        bill = parseFloat(bill);
        percentage = parseFloat(percentage);
        let tip = (percentage / 100) * bill;
        let total = bill + tip;
        document.getElementById("tipAmount").value = tip;
        document.getElementById("totalAmount").value = total;
        document.getElementById("errorMessage").textContent = "";
    }
}