/**
 * Yoga by Nats — lead capture + 7-day starter plan emails
 *
 * What it does when someone sends the booking form on the website:
 *   1. Adds a row to the "Leads" tab of this Google Sheet.
 *   2. Emails Natasha a notification with their details.
 *   3. Saves health forms (sent from /health/) to a separate "Health forms" tab and tells Natasha.
 *   (The 7-day plan email is switched off on the website; the code below is kept in case you want it back.)
 *
 * Setup (about 5 minutes) — see SETUP.md for the step-by-step.
 */

const NATS_EMAIL = "yogabynats@gmail.com";          // where new-lead notifications go, e.g. "hello@yogabynats.com"
const WEBSITE = "https://arahanthyadav-alt.github.io/yoga-by-nats/";
const WHATSAPP = "919922009105";            // optional, e.g. "919876543210" — shown in the plan email

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    if (d.type === "health") return saveHealth_(d);
    const sheet = getSheet_();
    sheet.appendRow([
      new Date(), clean_(d.name), clean_(d.phone), clean_(d.email), clean_(d.interest),
      d.freeSession ? "Yes" : "No", clean_(d.avatarText), clean_(d.friend), clean_(d.notes),
      (d.wantPlan && PLANS[d.avatar]) ? "Sent" : "No", "New"
    ]);
    if (NATS_EMAIL) notifyNats_(d);
    if (d.wantPlan && d.email && PLANS[d.avatar]) sendPlan_(d);
    return ContentService.createTextOutput("ok");
  } catch (err) {
    return ContentService.createTextOutput("error: " + err);
  }
}

function getSheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName("Leads");
  if (!sh) {
    sh = ss.insertSheet("Leads");
    sh.appendRow(["Received", "Name", "WhatsApp", "Email", "Interested in", "Free session",
                  "Avatar", "Friend's avatar", "Notes", "7-day plan", "Status"]);
    sh.setFrozenRows(1);
    sh.getRange("1:1").setFontWeight("bold");
  }
  return sh;
}

// Stops spreadsheet formulas being injected through the form.
function clean_(v) {
  v = String(v || "").slice(0, 2000);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function notifyNats_(d) {
  MailApp.sendEmail({
    to: NATS_EMAIL,
    subject: "New yoga enquiry: " + clean_(d.name) + (d.freeSession ? " (wants a free session)" : ""),
    body: [
      "Name: " + d.name, "WhatsApp: " + (d.phone || "-"), "Email: " + (d.email || "-"),
      "Interested in: " + d.interest, "Free session: " + (d.freeSession ? "Yes" : "Not now"),
      "Avatar: " + (d.avatarText || "-"), "Friend's avatar: " + (d.friend || "-"),
      "Notes: " + (d.notes || "-")
    ].join("\n")
  });
}

const PLANS = {
  earth: { name: "The Sleepy Mountain", focus: "build gentle energy and momentum", days: [
    "Start small: 3 slow sun salutations after you wake up. That's it.",
    "Chair pose: hold for 5 breaths, 3 times. Then 2 minutes of brisk, even 'wake-up' breathing.",
    "Take a 15-minute brisk walk, then hold Warrior I for 5 breaths on each side.",
    "5 sun salutations, a little quicker than day 1. Finish with Bridge pose, 3 times for 5 breaths.",
    "Before you touch your phone: 3 minutes of wake-up breathing, sitting tall.",
    "Your first full flow (15 min): sun salutations, Warrior I and II, Chair pose, Bridge, then rest.",
    "Check in: rate your energy from 1 to 10 compared with day 1. Repeat your favourite day."
  ]},
  water: { name: "The Feelings Wave", focus: "build stability and steady your emotional tides", days: [
    "2 minutes of box breathing (in 4, hold 4, out 4, hold 4). Skip the holds if you feel dizzy.",
    "Warrior II: hold for 5 breaths each side, twice. Feel your feet pressing down.",
    "Plank on your knees or toes: 3 holds of 20 seconds. Strength gives flexibility a home.",
    "Slow flow (10 min): cat-cow, low lunge, Warrior II, Tree pose. Move with your breath.",
    "Journal 3 lines before bed: what you felt today, and where you felt it in your body.",
    "Strength day: Chair pose, Warrior II, Plank and Bridge, 5 breaths each, 2 rounds.",
    "Check in: how steady do you feel from 1 to 10? Repeat the day that helped most."
  ]},
  fire: { name: "The Tiny Volcano", focus: "cool down, recover and avoid burnout", days: [
    "Child's pose for 8 slow breaths, making every exhale longer than the inhale.",
    "3 minutes of cooling breath: in for 4, out slowly through soft lips for 8.",
    "Seated forward fold for 1 minute. Not your deepest fold, your kindest one.",
    "Moon salutations (search 'chandra namaskar'): 3 rounds, slowly. No counting, no competing.",
    "Phone away 30 minutes before bed, then legs up the wall for 3 minutes.",
    "Yin practice (20 min): Child's pose, butterfly, sleeping swan, twist. Hold each for 2 to 3 minutes.",
    "Check in: rate your irritability and sleep from 1 to 10. Notice what softened."
  ]},
  air: { name: "The Wandering Cloud", focus: "ground a busy mind and build a routine", days: [
    "Same time, same place: stand in Mountain pose for 1 minute, feeling both feet.",
    "Tree pose: 5 breaths each side, eyes on one still point. Wobbling is welcome.",
    "Grounding breath for 3 minutes: in 4, short pause, out 6.",
    "Slow standing sequence (10 min): Mountain, Warrior II, Triangle, Tree. Hold, don't rush.",
    "Before bed: legs up the wall for 5 minutes and a warm drink. No screens.",
    "Yin or restorative (20 min): Child's pose, supported bridge, reclined twist.",
    "Check in: how well did you sleep this week, from 1 to 10? Keep the same practice time."
  ]},
  space: { name: "The Moon Child", focus: "come back into your body, gently", days: [
    "Body-scan breath for 3 minutes: on each exhale, notice one body part, feet to face.",
    "Walk barefoot for 5 minutes (indoors is fine), noticing every step.",
    "Gentle strength: Chair pose and Plank on your knees, 3 rounds of 5 breaths.",
    "Slow Hatha (10 min): cat-cow, Warrior II, Tree, Bridge. Name what you feel in each.",
    "Self-care check: water, a proper meal and 10 minutes outside. Then legs up the wall.",
    "Yoga nidra (search 'yoga nidra 20 minutes'), lying down, after a short stretch.",
    "Check in: how present did you feel this week, from 1 to 10? Repeat your favourite day."
  ]}
};

function sendPlan_(d) {
  const p = PLANS[d.avatar];
  const first = String(d.name || "").split(" ")[0];
  const days = p.days.map(function (t, i) {
    return '<tr><td style="padding:10px 14px;font-weight:600;white-space:nowrap;vertical-align:top;color:#14294b">Day ' + (i + 1) +
           '</td><td style="padding:10px 14px;color:#33415c">' + t + '</td></tr>';
  }).join("");
  const book = WHATSAPP ? "https://wa.me/" + WHATSAPP : WEBSITE + "#book";
  const html =
    '<div style="font-family:Arial,sans-serif;max-width:560px;margin:auto;color:#14294b">' +
    '<h1 style="font-family:Georgia,serif;font-weight:600">Hi ' + escapeHtml_(first) + ', here is your 7-day plan</h1>' +
    '<p>You\'re <strong>' + p.name + '</strong>. This week is about one thing: to <strong>' + p.focus + '</strong>.</p>' +
    '<p>Each day takes 5 to 20 minutes. Go gently, skip anything that hurts, and check with your doctor if you have a health condition or are pregnant.</p>' +
    '<table style="border-collapse:collapse;width:100%;background:#f3f6fb;border-radius:12px">' + days + '</table>' +
    '<p style="margin-top:24px">Want a plan made just for your body? Book your free consultation:</p>' +
    '<p><a href="' + book + '" style="background:#14294b;color:#fff;padding:12px 22px;border-radius:999px;text-decoration:none">Book my free session</a></p>' +
    '<p style="color:#6b7690;font-size:13px">Love,<br>Natasha · Yoga by Nats</p></div>';
  MailApp.sendEmail({ to: d.email, subject: "Your 7-day plan for " + p.name, htmlBody: html, name: "Yoga by Nats" });
}

function escapeHtml_(s) {
  return String(s).replace(/[&<>"']/g, function (c) {
    return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
  });
}

// Run this once from the editor to check the email looks right (sends to NATS_EMAIL).
function testPlanEmail() {
  sendPlan_({ name: "Test", email: NATS_EMAIL, avatar: "air" });
}

// ---- Health forms (from the /health/ page) ----
function saveHealth_(d) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName("Health forms");
  if (!sh) {
    sh = ss.insertSheet("Health forms");
    sh.appendRow(["Received", "Name", "WhatsApp", "Email", "Age", "Yoga before", "Conditions",
                  "Injuries / other", "Pregnancy", "Doctor said avoid exercise", "Hoping for", "Consent"]);
    sh.setFrozenRows(1);
    sh.getRange("1:1").setFontWeight("bold");
  }
  sh.appendRow([new Date(), clean_(d.name), clean_(d.phone), clean_(d.email), clean_(d.age), clean_(d.experience),
                clean_(d.conditions), clean_(d.details), clean_(d.pregnancy), clean_(d.doctorAdvice), clean_(d.goals), clean_(d.consent)]);
  if (NATS_EMAIL) {
    MailApp.sendEmail({
      to: NATS_EMAIL,
      subject: "Health form received: " + clean_(d.name),
      body: "A new health form has been saved in the \"Health forms\" tab of your leads sheet.\n\nName: " + d.name +
            "\nConditions: " + (d.conditions || "None ticked") + "\nPregnancy: " + d.pregnancy +
            "\nDoctor said avoid exercise: " + d.doctorAdvice + "\nInjuries / other: " + (d.details || "-")
    });
  }
  return ContentService.createTextOutput("ok");
}
