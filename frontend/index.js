fetch("http://127.0.0.1:8000/products/")
  .then((data) => data.json())
  .then(console.log);
