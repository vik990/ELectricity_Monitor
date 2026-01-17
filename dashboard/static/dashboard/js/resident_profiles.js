/* JavaScript for resident profiles page */

function sendManualAlert(profileId) {
    if (confirm('Send a usage alert to this profile? This will include current month usage summary.')) {
        fetch('/dashboard/resident_profile/send_manual_alert/' + profileId + '/', {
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
            if (data.success) {
                alert(data.message);
            } else {
                alert('Failed to send alert: ' + data.message);
            }
        })
        .catch(function(error) {
            alert('Error sending alert. Please check your email configuration.');
        });
    }
}