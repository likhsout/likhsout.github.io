/**
 * Contact form receiver for the portfolio site.
 *
 * Runs on your own Google account as an Apps Script web app. The site posts
 * the form here and this script emails it to you, so the form does not depend
 * on a third-party form service that content blockers tend to block.
 *
 * Set up (once):
 *   1. Open https://script.google.com and press "New project".
 *   2. Delete what is in the editor, paste this whole file, and save.
 *   3. Deploy > New deployment > type "Web app".
 *      Execute as: Me.   Who has access: Anyone.
 *   4. Approve the permission prompt (it asks to send email as you).
 *   5. Copy the "Web app URL" (it ends in /exec) into FORM_URL in tools/build.py.
 *
 * After editing this script later, use Deploy > Manage deployments > Edit >
 * Version "New version", so the URL stays the same.
 */

var MAX = { name: 120, email: 200, project: 80, message: 2000 };

function doPost(e) {
  try {
    var d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (d._honey) return reply(true); // a bot filled the hidden field: drop it quietly

    var name = clean(d.name, MAX.name);
    var email = clean(d.email, MAX.email);
    var project = clean(d.project, MAX.project) || 'Not specified';
    var message = String(d.message || '').trim().slice(0, MAX.message);

    if (name.length < 2 || message.length < 10 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
      return reply(false, 'Please fill in your name, a valid email and a message.');
    }
    if (MailApp.getRemainingDailyQuota() < 1) {
      return reply(false, 'The inbox is full for today. Please use email instead.');
    }

    MailApp.sendEmail({
      to: Session.getEffectiveUser().getEmail(),
      replyTo: email,
      subject: 'New project inquiry from ' + name + ' (portfolio)',
      body: 'Name: ' + name + '\nEmail: ' + email + '\nProject: ' + project + '\n\n' + message
    });
    return reply(true);
  } catch (err) {
    return reply(false, 'Something went wrong on the server.');
  }
}

// Opening the URL in a browser shows this, which is a quick way to check the deployment.
function doGet() {
  return reply(true, 'Contact form endpoint is running.');
}

function clean(v, max) {
  return String(v || '').replace(/[\r\n]+/g, ' ').trim().slice(0, max);
}

function reply(ok, message) {
  return ContentService.createTextOutput(JSON.stringify({ success: String(ok), message: message || '' }))
    .setMimeType(ContentService.MimeType.JSON);
}
