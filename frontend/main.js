/**
 * Loan Management System - Main JavaScript
 * Handles API calls, utilities, and common functions
 */

// API Base URL - Update this to match your backend
const API_BASE_URL = 'http://localhost:5000/api';

/**
 * Utility: Make API Request
 */
async function apiRequest(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });
        
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('API Request Error:', error);
        return {
            success: false,
            message: 'Network error. Please check your connection.'
        };
    }
}

/**
 * Utility: Show Alert Message
 */
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;
    
    // Find the first container or body
    const container = document.querySelector('.container') || document.body;
    container.insertBefore(alertDiv, container.firstChild);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

/**
 * Utility: Get User from Local Storage
 */
function getUser() {
    const userStr = localStorage.getItem('user');
    return userStr ? JSON.parse(userStr) : null;
}

/**
 * Utility: Get User Role
 */
function getUserRole() {
    return localStorage.getItem('role');
}

/**
 * Utility: Save User to Local Storage
 */
function saveUser(user, role) {
    localStorage.setItem('user', JSON.stringify(user));
    localStorage.setItem('role', role);
}

/**
 * Utility: Clear User Data (Logout)
 */
function logout() {
    localStorage.removeItem('user');
    localStorage.removeItem('role');
    window.location.href = 'index.html';
}

/**
 * Utility: Check Authentication
 */
function checkAuth() {
    const user = getUser();
    const role = getUserRole();
    
    if (!user || !role) {
        window.location.href = 'index.html';
        return null;
    }
    
    return { user, role };
}

/**
 * Utility: Format Currency
 */
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-IN', {
        style: 'currency',
        currency: 'INR',
        minimumFractionDigits: 0
    }).format(amount);
}

/**
 * Utility: Format Date
 */
function formatDate(dateString) {
    if (!dateString) return 'N/A';
    
    const date = new Date(dateString);
    return date.toLocaleDateString('en-IN', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

/**
 * Utility: Get Status Badge HTML
 */
function getStatusBadge(status) {
    const statusUpper = status ? status.toUpperCase() : 'PENDING';
    const statusMap = {
        'PENDING': 'badge-submitted',
        'SUBMITTED': 'badge-submitted',
        'APPROVED': 'badge-approved',
        'REJECTED': 'badge-rejected',
        'COMPLETED': 'badge-completed'
    };
    
    const badgeClass = statusMap[statusUpper] || 'badge-submitted';
    return `<span class="badge ${badgeClass}">${statusUpper}</span>`;
}

/**
 * Utility: Show Loading Spinner
 */
function showLoading(container) {
    const spinner = document.createElement('div');
    spinner.className = 'spinner';
    spinner.id = 'loading-spinner';
    container.appendChild(spinner);
}

/**
 * Utility: Hide Loading Spinner
 */
function hideLoading() {
    const spinner = document.getElementById('loading-spinner');
    if (spinner) {
        spinner.remove();
    }
}

/**
 * Utility: Validate Email
 */
function validateEmail(email) {
    const emailRegex = /^[^\s@]+@gmail\.com$/;
    return emailRegex.test(email);
}

/**
 * Utility: Calculate EMI
 */
function calculateEMI(principal, rate, tenure) {
    const monthlyRate = rate / 12 / 100;
    const emi = (principal * monthlyRate * Math.pow(1 + monthlyRate, tenure)) / 
                (Math.pow(1 + monthlyRate, tenure) - 1);
    return Math.round(emi);
}

/**
 * API: Login
 */
async function login(email, password, role) {
    return await apiRequest('/auth/login', {
        method: 'POST',
        body: JSON.stringify({ email, password, role })
    });
}

/**
 * API: Apply for Loan
 */
async function applyLoan(loanData) {
    return await apiRequest('/customer/apply-loan', {
        method: 'POST',
        body: JSON.stringify(loanData)
    });
}

/**
 * API: Get Customer Loans
 */
async function getCustomerLoans(customerId) {
    return await apiRequest(`/customer/get-loans/${customerId}`);
}

/**
 * API: Get Loan Details
 */
async function getLoanDetails(loanId) {
    return await apiRequest(`/customer/get-loan-details/${loanId}`);
}

/**
 * API: Make Payment
 */
async function makePayment(paymentData) {
    return await apiRequest('/customer/make-payment', {
        method: 'POST',
        body: JSON.stringify(paymentData)
    });
}

/**
 * API: Get Customer Details
 */
async function getCustomerDetails(customerId) {
    return await apiRequest(`/customer/get-customer-details/${customerId}`);
}

/**
 * API: Get All Loans (Employee)
 */
async function getAllLoans(status = null) {
    const endpoint = status ? `/employee/get-all-loans?status=${status}` : '/employee/get-all-loans';
    return await apiRequest(endpoint);
}

/**
 * API: Approve Loan
 */
async function approveLoan(loanId, employeeId) {
    return await apiRequest('/employee/approve-loan', {
        method: 'POST',
        body: JSON.stringify({ loan_id: loanId, employee_id: employeeId })
    });
}

/**
 * API: Reject Loan
 */
async function rejectLoan(loanId, employeeId) {
    return await apiRequest('/employee/reject-loan', {
        method: 'POST',
        body: JSON.stringify({ loan_id: loanId, employee_id: employeeId })
    });
}

/**
 * API: Get Statistics
 */
async function getStatistics() {
    return await apiRequest('/employee/get-statistics');
}

/**
 * API: Get All Customers
 */
async function getAllCustomers() {
    return await apiRequest('/employee/get-all-customers');
}

/**
 * API: Get All Employees
 */
async function getAllEmployees() {
    return await apiRequest('/employee/get-all-employees');
}

/**
 * Initialize common navigation
 */
function initNavigation() {
    const logoutBtn = document.getElementById('logout-btn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', (e) => {
            e.preventDefault();
            if (confirm('Are you sure you want to logout?')) {
                logout();
            }
        });
    }
}

// Initialize navigation on page load
document.addEventListener('DOMContentLoaded', initNavigation);