// Mobile menu toggle functionality
document.addEventListener('DOMContentLoaded', function() {
    const mobileMenuToggle = document.querySelector('.mobile-menu-toggle');
    const sidebar = document.querySelector('.sidebar');
    const mainContent = document.querySelector('.main-content');

    if (mobileMenuToggle && sidebar && mainContent) {
        mobileMenuToggle.addEventListener('click', function() {
            sidebar.classList.toggle('active');
            mainContent.classList.toggle('sidebar-active');
        });

        // Close mobile menu when clicking outside
        document.addEventListener('click', function(event) {
            if (!mobileMenuToggle.contains(event.target) && !sidebar.contains(event.target)) {
                sidebar.classList.remove('active');
                mainContent.classList.remove('sidebar-active');
            }
        });

        // Close mobile menu when clicking on a link
        sidebar.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', function() {
                sidebar.classList.remove('active');
                mainContent.classList.remove('sidebar-active');
            });
        });
    }
});

// Form enhancement - add loading state to buttons
document.addEventListener('DOMContentLoaded', function() {
    const forms = document.querySelectorAll('form');

    forms.forEach(form => {
        form.addEventListener('submit', function() {
            const submitButtons = form.querySelectorAll('button[type="submit"], input[type="submit"]');
            submitButtons.forEach(button => {
                button.disabled = true;
                button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
            });
        });
    });
});

// Add smooth scrolling for anchor links
document.addEventListener('DOMContentLoaded', function() {
    const anchorLinks = document.querySelectorAll('a[href^="#"]');

    anchorLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            const targetId = this.getAttribute('href').substring(1);
            const targetElement = document.getElementById(targetId);

            if (targetElement) {
                e.preventDefault();
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
});

document.addEventListener('DOMContentLoaded', function() {
    const tableRows = document.querySelectorAll('table tbody tr');

    tableRows.forEach(row => {
        row.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.03) translateX(5px)';
            this.style.transition = 'all 0.3s ease';
            this.style.boxShadow = '0 4px 15px rgba(37, 99, 235, 0.3)';
        });

        row.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1) translateX(0)';
            this.style.boxShadow = 'none';
        });
    });
});

// Alert auto-dismiss functionality
document.addEventListener('DOMContentLoaded', function() {
    const alerts = document.querySelectorAll('.alert');

    alerts.forEach(alert => {
        // Auto-dismiss success and info alerts after 5 seconds
        if (alert.classList.contains('alert-success') || alert.classList.contains('alert-info')) {
            setTimeout(() => {
                alert.style.opacity = '0';
                alert.style.transform = 'translateY(-10px)';
                alert.style.transition = 'all 0.3s ease';

                setTimeout(() => {
                    alert.remove();
                }, 300);
            }, 5000);
        }

        // Add close button to all alerts
        const closeButton = document.createElement('button');
        closeButton.innerHTML = '<i class="fas fa-times"></i>';
        closeButton.style.background = 'none';
        closeButton.style.border = 'none';
        closeButton.style.cursor = 'pointer';
        closeButton.style.fontSize = '0.875rem';
        closeButton.style.opacity = '0.7';
        closeButton.style.marginLeft = 'auto';
        closeButton.style.padding = '0';

        closeButton.addEventListener('click', function() {
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-10px)';
            alert.style.transition = 'all 0.3s ease';

            setTimeout(() => {
                alert.remove();
            }, 300);
        });

        alert.appendChild(closeButton);
    });
});

// Theme toggle functionality
document.addEventListener('DOMContentLoaded', function() {
    const themeToggle = document.querySelector('.theme-toggle');
    const body = document.body;

    // Check for saved theme preference or default to light mode
    const currentTheme = localStorage.getItem('theme') || 'light';
    body.setAttribute('data-theme', currentTheme);

    // Update icon based on current theme
    updateThemeIcon(currentTheme);

    themeToggle.addEventListener('click', function() {
        const currentTheme = body.getAttribute('data-theme');
        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';

        body.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);
        updateThemeIcon(newTheme);

        // Add smooth transition
        body.style.transition = 'background-color 0.3s ease, color 0.3s ease';
        setTimeout(() => {
            body.style.transition = '';
        }, 300);
    });

    function updateThemeIcon(theme) {
        const icon = themeToggle.querySelector('i');
        if (theme === 'dark') {
            icon.className = 'fas fa-sun';
        } else {
            icon.className = 'fas fa-moon';
        }
    }
});

// Search and filter for Appliances and Usage Records tables
document.addEventListener('DOMContentLoaded', function() {
    const container = document.querySelector('.container');
    if (!container) return;

    // Add search input dynamically to Appliances and Usage Records pages
    if (window.location.pathname.includes('/appliances/') || window.location.pathname.includes('/usage_records/')) {
        const table = container.querySelector('table');
        if (!table) return;

        const searchDiv = document.createElement('div');
        searchDiv.style.marginBottom = '1rem';

        const searchLabel = document.createElement('label');
        searchLabel.textContent = 'Search: ';
        searchLabel.setAttribute('for', 'searchInput');
        searchDiv.appendChild(searchLabel);

        const searchInput = document.createElement('input');
        searchInput.type = 'text';
        searchInput.id = 'searchInput';
        searchInput.placeholder = 'Type to filter...';
        searchInput.style.padding = '0.3rem';
        searchInput.style.width = '200px';
        searchDiv.appendChild(searchInput);

        container.insertBefore(searchDiv, table);

        searchInput.addEventListener('input', function() {
            const filter = searchInput.value.toLowerCase();
            const rows = table.tBodies[0].rows;
            for (let row of rows) {
                const text = row.textContent.toLowerCase();
                row.style.display = text.includes(filter) ? '' : 'none';
            }
        });
    }
});

// Table sorting for Appliances and Usage Records tables
document.addEventListener('DOMContentLoaded', function() {
    const container = document.querySelector('.container');
    if (!container) return;

    if (window.location.pathname.includes('/appliances/') || window.location.pathname.includes('/usage_records/')) {
        const tables = container.querySelectorAll('table');
        tables.forEach(function(table) {
            makeTableSortable(table);
        });
    }

    function makeTableSortable(table) {
        const headers = table.tHead.rows[0].cells;
        for (let i = 0; i < headers.length; i++) {
            headers[i].style.cursor = 'pointer';
            headers[i].addEventListener('click', function() {
                sortTableByColumn(table, i);
            });
        }
    }

    function sortTableByColumn(table, columnIndex) {
        const tbody = table.tBodies[0];
        const rows = Array.from(tbody.rows);
        const isNumeric = !isNaN(rows[0].cells[columnIndex].textContent.trim());
        const currentIsAsc = table.getAttribute('data-sort-dir') === 'asc';
        rows.sort(function(a, b) {
            let aText = a.cells[columnIndex].textContent.trim();
            let bText = b.cells[columnIndex].textContent.trim();
            if (isNumeric) {
                aText = parseFloat(aText);
                bText = parseFloat(bText);
            }
            if (aText < bText) return currentIsAsc ? 1 : -1;
            if (aText > bText) return currentIsAsc ? -1 : 1;
            return 0;
        });
        rows.forEach(function(row) {
            tbody.appendChild(row);
        });
        table.setAttribute('data-sort-dir', currentIsAsc ? 'desc' : 'asc');
    }
});

// Client-side form validation for Add Appliance and Add Usage Record forms
document.addEventListener('DOMContentLoaded', function() {
    const addApplianceForm = document.querySelector('form:has(input[name="name"])');
    const addUsageForm = document.querySelector('form:has(input[name="date"])');

    if (addApplianceForm) {
        addApplianceForm.addEventListener('submit', function(e) {
            const powerInput = addApplianceForm.querySelector('input[name="power_rating"]');
            if (powerInput && (isNaN(powerInput.value) || powerInput.value <= 0)) {
                e.preventDefault();
                alert('Please enter a valid positive number for Power Rating.');
                powerInput.focus();
            }
        });
    }

    if (addUsageForm) {
        addUsageForm.addEventListener('submit', function(e) {
            const hoursInput = addUsageForm.querySelector('input[name="hours_used"]');
            const dateInput = addUsageForm.querySelector('input[name="date"]');
            if (hoursInput && (isNaN(hoursInput.value) || hoursInput.value <= 0)) {
                e.preventDefault();
                alert('Please enter a valid positive number for Hours Used.');
                hoursInput.focus();
            }
            if (dateInput && !dateInput.value) {
                e.preventDefault();
                alert('Please select a valid date.');
                dateInput.focus();
            }
        });
    }
});

// AJAX form submissions for Add Appliance and Add Usage Record forms
document.addEventListener('DOMContentLoaded', function() {
    const forms = document.querySelectorAll('form[method="post"]');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            const url = form.action || window.location.href;
            const formData = new FormData(form);
            fetch(url, {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Requested-With': 'XMLHttpRequest',
                },
            })
            .then(function(response) {
                if (response.redirected) {
                    window.location.href = response.url;
                } else {
                    return response.text();
                }
            })
            .then(function(data) {
                if (data) {
                    alert('Form submitted successfully.');
                }
            })
            .catch(function() {
                alert('An error occurred while submitting the form.');
            });
        });
    });
});

// Enhanced delete confirmations with custom modals
document.addEventListener('DOMContentLoaded', function() {
    const deleteButtons = document.querySelectorAll('a.btn-danger');
    deleteButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            if (confirm('Are you sure you want to delete this item?')) {
                window.location.href = button.href;
            }
        });
    });
});

// Tooltips on buttons and table rows
document.addEventListener('DOMContentLoaded', function() {
    const tooltipElements = document.querySelectorAll('a.btn, button, th, td');
    tooltipElements.forEach(function(el) {
        el.setAttribute('title', el.textContent.trim());
    });
});

// Placeholder for live data updates (polling every 60 seconds)
setInterval(function() {
    // Implement AJAX polling to refresh data if backend supports it
    console.log('Polling for live data updates...');
}, 60000);

// Pagination with AJAX for tables with many rows
document.addEventListener('DOMContentLoaded', function() {
    const tables = document.querySelectorAll('table');
    tables.forEach(function(table) {
        const rowsPerPage = 10;
        const tbody = table.tBodies[0];
        const rows = Array.from(tbody.rows);
        if (rows.length <= rowsPerPage) return;

        let currentPage = 1;
        const totalPages = Math.ceil(rows.length / rowsPerPage);

        const paginationDiv = document.createElement('div');
        paginationDiv.className = 'pagination-controls';
        paginationDiv.style.marginTop = '1rem';

        function renderPage(page) {
            currentPage = page;
            const start = (page - 1) * rowsPerPage;
            const end = start + rowsPerPage;
            rows.forEach(function(row, index) {
                row.style.display = (index >= start && index < end) ? '' : 'none';
            });
            renderPagination();
        }

        function renderPagination() {
            paginationDiv.innerHTML = '';
            for (let i = 1; i <= totalPages; i++) {
                const btn = document.createElement('button');
                btn.textContent = i;
                btn.className = (i === currentPage) ? 'active' : '';
                btn.addEventListener('click', function() {
                    renderPage(i);
                });
                paginationDiv.appendChild(btn);
            }
        }

        table.parentNode.insertBefore(paginationDiv, table.nextSibling);
        renderPage(1);
    });
});

// Appliance search functionality
document.addEventListener('DOMContentLoaded', function() {
    const searchInput = document.getElementById('applianceSearch');
    const appliancesTable = document.getElementById('appliancesTable');

    if (searchInput && appliancesTable) {
        searchInput.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase();
            const rows = appliancesTable.querySelectorAll('tbody tr');

            rows.forEach(row => {
                const text = row.textContent.toLowerCase();
                const shouldShow = text.includes(searchTerm);
                row.style.display = shouldShow ? '' : 'none';
            });
        });
    }
});

// Loading state management
function showLoading() {
    const loadingOverlay = document.createElement('div');
    loadingOverlay.className = 'loading-overlay';
    loadingOverlay.innerHTML = '<div class="loading-spinner"></div>';
    loadingOverlay.id = 'loadingOverlay';
    document.body.appendChild(loadingOverlay);
}

function hideLoading() {
    const loadingOverlay = document.getElementById('loadingOverlay');
    if (loadingOverlay) {
        loadingOverlay.remove();
    }
}

// Auto-hide alerts after 5 seconds
document.addEventListener('DOMContentLoaded', function() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => {
                alert.remove();
            }, 300);
        }, 5000);
    });
});

// Enhanced form validation
document.addEventListener('DOMContentLoaded', function() {
    const forms = document.querySelectorAll('form[data-validate="true"]');

    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;

            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    field.classList.add('error');
                    isValid = false;
                } else {
                    field.classList.remove('error');
                }
            });

            if (!isValid) {
                e.preventDefault();
                showNotification('Please fill in all required fields', 'error');
            }
        });
    });
});

// Notification system
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type}`;
    notification.innerHTML = `
        <i class="fas fa-${type === 'error' ? 'exclamation-circle' : type === 'success' ? 'check-circle' : 'info-circle'}"></i>
        ${message}
        <button class="alert-close" onclick="this.parentElement.remove()">&times;</button>
    `;

    const container = document.querySelector('.page-content') || document.body;
    container.insertBefore(notification, container.firstChild);

    // Auto-remove after 5 seconds
    setTimeout(() => {
        notification.style.opacity = '0';
        setTimeout(() => notification.remove(), 300);
    }, 5000);
}

// Automatic usage alerts checking
function checkUsageAlerts() {
    if (confirm('Check electricity usage for all residents and send automatic alerts to those with high consumption?')) {
        // Show loading state
        const button = event.target.closest('.action-item');
        const originalHTML = button.innerHTML;
        button.innerHTML = '<i class="fas fa-spinner fa-spin"></i><span>Checking...</span>';
        button.disabled = true;

        fetch('/dashboard/check_usage_alerts/', {
            method: 'POST',
            headers: {
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value,
                'Content-Type': 'application/json',
            },
        })
        .then(function(response) {
            return response.json();
        })
        .then(function(data) {
            // Restore button
            button.innerHTML = originalHTML;
            button.disabled = false;

            if (data.success) {
                let message = data.message;

                // Show detailed breakdown if alerts were sent
                if (data.alerts_sent > 0 && data.high_usage_residents) {
                    message += '\n\nAlert Details:';
                    data.high_usage_residents.forEach(function(resident) {
                        const status = resident.email_failed ? ' (Email failed)' : ' (Email sent)';
                        message += `\n• ${resident.name}: ${resident.usage} kWh (MUR ${resident.cost})${status}`;
                    });
                }

                alert(message);

                // Reload page to show any new alerts in the dashboard
                if (data.alerts_sent > 0) {
                    location.reload();
                }
            } else {
                alert('Failed to check alerts: ' + data.message);
            }
        })
        .catch(function(error) {
            // Restore button
            button.innerHTML = originalHTML;
            button.disabled = false;
            alert('Error checking usage alerts. Please check your email configuration.');
        });
    }
}
