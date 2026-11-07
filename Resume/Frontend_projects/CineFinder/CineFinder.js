const options = {
  method: "GET",
  headers: {
    accept: "application/json",
    Authorization: "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiIzZmRhNzUyOTg3OGM1MTBiOWJiZjRjMDE5YTI2MDdkMiIsIm5iZiI6MTc5MjEyMDIwNi41MjgsInN1YiI6IjZhZDE5NThlZmM2NDEzYTZiOTFkMTBiYiIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.BhuIgucrVm6FFgmyjv3crvvjkpX-NbFRy46bJCbt57I"
  }
};

fetch("https://api.themoviedb.org/3/movie/popular", options)
  .then(response => response.json())
  .then(data => console.log(data))
  .catch(error => console.error(error));