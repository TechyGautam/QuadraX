
import './Login.css';

function Login() {
  return (
    <div className="login-container">
      <div className="login-box">

        <h1>Welcome Back!</h1>
        <p>Login to your Blood Donor Finder account</p>

        <form>
          <div className="input-group">
            <label>Email Address</label>
            <input
              type="email"
              placeholder="Enter your email"
              required
            />
          </div>

          <div className="input-group">
            <label>Password</label>
            <input
              type="password"
              placeholder="Enter your password"
              required
            />
          </div>

          <button type="submit">Login</button>
        </form>

<div className="login-links">
  <a href="#">Forgot Password?</a>

  <p>
    Don't have an account? <a href="#">Register</a>
  </p>

  <a href="/">Back to Home</a>
</div>

      </div>
    </div>
  );
}

export default Login;
