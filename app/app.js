// Sample Web Application Logic

// Valid users for testing
const validUsers = {
    'admin': 'admin123',
    'user1': 'password123',
    'testuser': 'testpass'
};

// Store for registered users
let registeredUsers = {};

// Approval requests
let approvalRequests = [
    { id: 'REQ001', status: 'pending', description: 'Feature Request A' },
    { id: 'REQ002', status: 'pending', description: 'Feature Request B' }
];

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    // Login form handler
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        loginForm.addEventListener('submit', handleLogin);
    }

    // Logout button handler
    const logoutBtn = document.getElementById('logout-btn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', handleLogout);
    }

    // Register form handler
    const registerForm = document.getElementById('register-form');
    if (registerForm) {
        registerForm.addEventListener('submit', handleRegister);
    }

    // Approval form handler
    const approvalForm = document.getElementById('approval-form');
    if (approvalForm) {
        approvalForm.addEventListener('submit', handleApproval);
    }

    // Load approval requests
    loadApprovalRequests();
}

function handleLogin(e) {
    e.preventDefault();
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    const messageDiv = document.getElementById('login-message');

    // Check against valid users or registered users
    if ((validUsers[username] && validUsers[username] === password) || 
        (registeredUsers[username] && registeredUsers[username] === password)) {
        messageDiv.textContent = 'Login successful!';
        messageDiv.className = 'message success';
        
        // Show dashboard
        setTimeout(() => {
            document.getElementById('login-section').classList.add('hidden');
            document.getElementById('dashboard-section').classList.remove('hidden');
            document.getElementById('user-name').textContent = username;
        }, 1000);
    } else {
        messageDiv.textContent = 'Invalid username or password';
        messageDiv.className = 'message error';
    }
}

function handleLogout() {
    document.getElementById('dashboard-section').classList.add('hidden');
    document.getElementById('login-section').classList.remove('hidden');
    document.getElementById('login-form').reset();
    document.getElementById('login-message').textContent = '';
    document.getElementById('register-message').textContent = '';
    document.getElementById('approval-message').textContent = '';
}

function handleRegister(e) {
    e.preventDefault();
    const username = document.getElementById('new-username').value;
    const email = document.getElementById('new-email').value;
    const password = document.getElementById('new-password').value;
    const messageDiv = document.getElementById('register-message');

    if (validUsers[username] || registeredUsers[username]) {
        messageDiv.textContent = 'Username already exists';
        messageDiv.className = 'message error';
    } else {
        registeredUsers[username] = password;
        messageDiv.textContent = `User ${username} registered successfully!`;
        messageDiv.className = 'message success';
        document.getElementById('register-form').reset();
    }
}

function handleApproval(e) {
    e.preventDefault();
    const requestId = document.getElementById('request-id').value;
    const messageDiv = document.getElementById('approval-message');

    const request = approvalRequests.find(req => req.id === requestId);
    if (request && request.status === 'pending') {
        request.status = 'approved';
        messageDiv.textContent = `Request ${requestId} approved successfully!`;
        messageDiv.className = 'message success';
        loadApprovalRequests();
        document.getElementById('approval-form').reset();
    } else if (request && request.status === 'approved') {
        messageDiv.textContent = `Request ${requestId} is already approved`;
        messageDiv.className = 'message error';
    } else {
        messageDiv.textContent = `Request ${requestId} not found`;
        messageDiv.className = 'message error';
    }
}

function loadApprovalRequests() {
    const approvalList = document.getElementById('approval-list');
    if (approvalList) {
        approvalList.innerHTML = '';
        approvalRequests.forEach(req => {
            const item = document.createElement('div');
            item.className = 'approval-item';
            item.innerHTML = `
                <strong>${req.id}</strong>: ${req.description} 
                <span style="float: right; color: ${req.status === 'pending' ? '#ffc107' : '#28a745'};">
                    ${req.status.toUpperCase()}
                </span>
            `;
            approvalList.appendChild(item);
        });
    }
}

