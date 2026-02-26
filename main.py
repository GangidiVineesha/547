<!DOCTYPE html>
<html>
<head>
  <title>User Registration Form</title>
  <script>
    function validateForm() {
      var name = document.getElementById("name").value.trim();
      var email = document.getElementById("email").value.trim();
      var password = document.getElementById("password").value.trim();

      if (name === "" || email === "" || password === "") {
        alert("All fields are required!");
        return false;
      }

      if (password.length < 6) {
        alert("Password must be at least 6 characters long.");
        return false;
      }

      alert("Registration Successful!");
      return true;
    }
  </script>
</head>
<body>

  <h2>Event Registration Form</h2>

  <form onsubmit="return validateForm()">
    <label for="name">Name:</label>
    <input type="text" id="name" required>
    <br><br>

    <label for="email">Email:</label>
    <input type="email" id="email" required>
    <br><br>

    <label for="password">Password:</label>
    <input type="password" id="password" required>
    <br><br>

    <input type="submit" value="Register">
  </form>

</body>
</html>