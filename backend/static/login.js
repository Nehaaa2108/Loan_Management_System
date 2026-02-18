let selectedRole = 'customer';
console.log("DEFAULT ROLE:", selectedRole);

// Role Toggle
document.querySelectorAll('.role-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.role-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        selectedRole = btn.dataset.role;
        console.log("ROLE CHANGED TO:", selectedRole); // 👈 DEBUG
    });
});

// Form Submission
document.getElementById('login-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    console.log("LOGIN SUBMIT ROLE:", selectedRole); // 👈 DEBUG

    // Clear previous errors
    document.getElementById('email-error').textContent = '';
    document.getElementById('password-error').textContent = '';
    document.getElementById('alert-container').innerHTML = '';

    const email = document.getElementById('email').value.trim();
    const password = document.getElementById('password').value.trim();

    // Validation
    if (!validateEmail(email)) {
        document.getElementById('email-error').textContent = 'Please enter a valid Gmail address';
        return;
    }

    if (password.length < 6) {
        document.getElementById('password-error').textContent = 'Password must be at least 6 characters';
        return;
    }

    // Show loading
    const submitBtn = e.target.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Logging in...';
    submitBtn.disabled = true;

    try {
        const response = await login(email, password, selectedRole);

        if (response.success) {
            saveUser(response.user, 'customer'); // hardcode for now

            setTimeout(() => {
                window.location.href = 'customer_dashboard.html';
            }, 500);

        } else {
            showLoginError(response.message || 'Invalid credentials', submitBtn, originalText);
        }
    } catch (error) {
        console.error('Login error:', error);
        showLoginError('An error occurred. Please try again.', submitBtn, originalText);
    }
});

function showLoginError(message, submitBtn, originalText) {
    const alertDiv = document.createElement('div');
    alertDiv.className = 'alert alert-error';
    alertDiv.textContent = message;
    document.getElementById('alert-container').appendChild(alertDiv);

    submitBtn.innerHTML = originalText;
    submitBtn.disabled = false;
}
