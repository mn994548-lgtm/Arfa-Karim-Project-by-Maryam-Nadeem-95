/* =====================================================
   DATA: subjects and 10 saved students (st1 to st10)
   Password pattern: st1 -> pass1, st2 -> pass2, ...
   ===================================================== */

const catalog = {
  CS101: { name: "Programming Fundamentals", credit: 3, teacher: "Dr. Ahmed",   held: 40 },
  CS205: { name: "Web Development",          credit: 3, teacher: "Ms. Sara",    held: 36 },
  CS210: { name: "Database Systems",         credit: 3, teacher: "Mr. Bilal",   held: 38 },
  CS301: { name: "Data Structures",          credit: 3, teacher: "Dr. Kamran",  held: 38 },
  CS320: { name: "Operating Systems",        credit: 3, teacher: "Ms. Nida",    held: 36 },
  MT101: { name: "Calculus",                 credit: 3, teacher: "Dr. Hina",    held: 40 },
  MT102: { name: "Linear Algebra",           credit: 3, teacher: "Mr. Usman",   held: 38 },
  GN101: { name: "English Composition",      credit: 2, teacher: "Ms. Ayesha",  held: 20 },
  GN102: { name: "Islamic Studies",          credit: 2, teacher: "Mr. Hassan",  held: 20 }
};

/* courses: [subject code, classes attended, marks out of 100] */
const students = [
  { id: "st1", pass: "pass1", name: "Ali Raza", father: "Muhammad Raza", roll: "BSCS-24-001",
    program: "BS Computer Science", semester: 3, feeTotal: 85000, feePaid: 85000, fines: [],
    courses: [["CS101", 38, 88], ["CS205", 33, 91], ["CS210", 27, 67], ["MT101", 35, 72], ["GN101", 19, 81]] },

  { id: "st2", pass: "pass2", name: "Ayesha Khan", father: "Imran Khan", roll: "BSCS-24-002",
    program: "BS Computer Science", semester: 3, feeTotal: 85000, feePaid: 60000,
    fines: [{ reason: "Library late return", date: "12 Oct 2026", amount: 500, paid: false }],
    courses: [["CS101", 36, 79], ["CS205", 34, 85], ["CS210", 31, 74], ["MT101", 38, 90], ["GN101", 18, 70]] },

  { id: "st3", pass: "pass3", name: "Hamza Ahmed", father: "Tariq Ahmed", roll: "BSCS-24-003",
    program: "BS Computer Science", semester: 3, feeTotal: 85000, feePaid: 42500,
    fines: [
      { reason: "Late fee submission", date: "05 Sep 2026", amount: 1500, paid: false },
      { reason: "Lab equipment damage", date: "21 Oct 2026", amount: 2000, paid: false }
    ],
    courses: [["CS101", 30, 62], ["CS205", 28, 58], ["CS210", 25, 55], ["MT101", 29, 66], ["GN101", 15, 60]] },

  { id: "st4", pass: "pass4", name: "Fatima Noor", father: "Noor Muhammad", roll: "BSSE-24-004",
    program: "BS Software Engineering", semester: 3, feeTotal: 85000, feePaid: 85000, fines: [],
    courses: [["CS101", 39, 95], ["CS205", 36, 93], ["CS210", 36, 89], ["MT101", 40, 92], ["GN101", 20, 88]] },

  { id: "st5", pass: "pass5", name: "Usman Tariq", father: "Tariq Mehmood", roll: "BSSE-24-005",
    program: "BS Software Engineering", semester: 5, feeTotal: 90000, feePaid: 90000,
    fines: [{ reason: "Parking violation", date: "02 Nov 2026", amount: 300, paid: false }],
    courses: [["CS301", 35, 77], ["CS320", 33, 81], ["CS210", 34, 73], ["MT102", 36, 69], ["GN102", 18, 84]] },

  { id: "st6", pass: "pass6", name: "Zainab Malik", father: "Malik Aslam", roll: "BSIT-24-006",
    program: "BS Information Technology", semester: 5, feeTotal: 90000, feePaid: 45000, fines: [],
    courses: [["CS301", 37, 86], ["CS320", 30, 64], ["CS205", 32, 78], ["MT102", 31, 71], ["GN102", 17, 76]] },

  { id: "st7", pass: "pass7", name: "Bilal Hussain", father: "Hussain Shah", roll: "BSIT-24-007",
    program: "BS Information Technology", semester: 5, feeTotal: 90000, feePaid: 0,
    fines: [
      { reason: "Late fee submission", date: "10 Sep 2026", amount: 2000, paid: false },
      { reason: "Lost library book", date: "18 Oct 2026", amount: 1200, paid: false }
    ],
    courses: [["CS301", 24, 48], ["CS320", 22, 52], ["CS205", 25, 61], ["MT102", 27, 55], ["GN102", 14, 58]] },

  { id: "st8", pass: "pass8", name: "Mariam Saeed", father: "Saeed Anwar", roll: "BSCS-23-008",
    program: "BS Computer Science", semester: 5, feeTotal: 90000, feePaid: 90000, fines: [],
    courses: [["CS301", 38, 90], ["CS320", 35, 87], ["CS210", 37, 91], ["MT102", 38, 85], ["GN102", 19, 93]] },

  { id: "st9", pass: "pass9", name: "Hassan Ali", father: "Ali Akbar", roll: "BSSE-23-009",
    program: "BS Software Engineering", semester: 3, feeTotal: 85000, feePaid: 70000,
    fines: [{ reason: "Library late return", date: "29 Oct 2026", amount: 400, paid: false }],
    courses: [["CS101", 33, 69], ["CS205", 29, 73], ["CS210", 30, 64], ["MT101", 31, 68], ["GN101", 16, 72]] },

  { id: "st10", pass: "pass10", name: "Sana Iqbal", father: "Iqbal Hussain", roll: "BSCS-23-010",
    program: "BS Computer Science", semester: 5, feeTotal: 90000, feePaid: 90000, fines: [],
    courses: [["CS301", 38, 94], ["CS320", 34, 82], ["CS205", 35, 88], ["MT102", 37, 79], ["GN102", 20, 90]] }
];

/* =====================================================
   HELPERS
   ===================================================== */
let current = null;

function $(id) { return document.getElementById(id); }
function money(n) { return "Rs. " + n.toLocaleString("en-US"); }

function gradeFor(marks) {
  if (marks >= 85) return { grade: "A",  points: 4.0 };
  if (marks >= 80) return { grade: "A-", points: 3.7 };
  if (marks >= 75) return { grade: "B+", points: 3.3 };
  if (marks >= 70) return { grade: "B",  points: 3.0 };
  if (marks >= 65) return { grade: "C+", points: 2.5 };
  if (marks >= 60) return { grade: "C",  points: 2.0 };
  if (marks >= 50) return { grade: "D",  points: 1.0 };
  return { grade: "F", points: 0.0 };
}

function calcGPA(s) {
  let pts = 0, cr = 0;
  s.courses.forEach(function (c) {
    const credit = catalog[c[0]].credit;
    pts += gradeFor(c[2]).points * credit;
    cr += credit;
  });
  return pts / cr;
}

function overallAttendance(s) {
  let held = 0, att = 0;
  s.courses.forEach(function (c) { held += catalog[c[0]].held; att += c[1]; });
  return (att / held) * 100;
}

function unpaidFine(s) {
  return s.fines.filter(function (f) { return !f.paid; })
                .reduce(function (sum, f) { return sum + f.amount; }, 0);
}

function stat(label, value, cls) {
  return '<div class="stat"><div class="label">' + label + '</div><div class="value ' +
         (cls || "") + '">' + value + "</div></div>";
}

/* =====================================================
   LOGIN / LOGOUT
   ===================================================== */
function doLogin() {
  const id = $("userId").value.trim().toLowerCase();
  const pass = $("userPass").value;
  const error = $("loginError");

  if (id === "" || pass === "") {
    error.textContent = "Please enter both ID and password.";
    return;
  }

  const found = students.find(function (s) { return s.id === id && s.pass === pass; });

  if (!found) {
    error.textContent = "Incorrect ID or password. Try again.";
    $("userPass").value = "";
    return;
  }

  error.textContent = "";
  current = found;
  try { sessionStorage.setItem("portalUser", found.id); } catch (e) {}
  openPortal();
}

function doLogout() {
  current = null;
  try { sessionStorage.removeItem("portalUser"); } catch (e) {}
  $("app").classList.add("hidden");
  $("loginScreen").classList.remove("hidden");
  $("userId").value = "";
  $("userPass").value = "";
  $("loginError").textContent = "";
}

$("loginBtn").addEventListener("click", doLogin);
$("logoutBtn").addEventListener("click", doLogout);
$("userPass").addEventListener("keydown", function (e) { if (e.key === "Enter") doLogin(); });
$("userId").addEventListener("keydown", function (e) { if (e.key === "Enter") doLogin(); });

$("togglePass").addEventListener("click", function () {
  const input = $("userPass");
  const show = input.type === "password";
  input.type = show ? "text" : "password";
  this.textContent = show ? "Hide" : "Show";
});

/* =====================================================
   PAGE SWITCHING
   ===================================================== */
const navButtons = document.querySelectorAll(".nav-btn");
const pages = document.querySelectorAll(".page");

function showPage(id) {
  pages.forEach(function (p) { p.classList.toggle("active", p.id === id); });
  navButtons.forEach(function (b) { b.classList.toggle("active", b.dataset.page === id); });
  window.scrollTo(0, 0);
  if (id === "fees") animateFeeBar();
}

navButtons.forEach(function (btn) {
  btn.addEventListener("click", function () { showPage(btn.dataset.page); });
});

function openPortal() {
  $("loginScreen").classList.add("hidden");
  $("app").classList.remove("hidden");
  $("sideName").textContent = current.name;
  $("sideId").textContent = "ID: " + current.id;
  $("avatar").textContent = current.name.charAt(0);
  renderAll();
  showPage("dashboard");
}

function renderAll() {
  renderDashboard();
  renderCourses();
  renderFees();
  renderAttendance();
  renderResults();
}

/* =====================================================
   DASHBOARD
   ===================================================== */
function renderDashboard() {
  const s = current;
  const due = s.feeTotal - s.feePaid;
  const fine = unpaidFine(s);
  const att = overallAttendance(s);

  $("welcomeTitle").textContent = "Welcome, " + s.name;

  $("dashStats").innerHTML =
    stat("Fee status", due === 0 ? "Cleared" : "Due " + money(due), due === 0 ? "good" : "bad") +
    stat("Unpaid fine", fine === 0 ? "None" : money(fine), fine === 0 ? "good" : "warn") +
    stat("Enrolled subjects", s.courses.length) +
    stat("Current GPA", calcGPA(s).toFixed(2)) +
    stat("Attendance", att.toFixed(1) + "%", att < 75 ? "bad" : "good");

  $("profileTable").innerHTML =
    "<tr><td>Name</td><td>" + s.name + "</td></tr>" +
    "<tr><td>Father name</td><td>" + s.father + "</td></tr>" +
    "<tr><td>Student ID</td><td>" + s.id + "</td></tr>" +
    "<tr><td>Roll number</td><td>" + s.roll + "</td></tr>" +
    "<tr><td>Program</td><td>" + s.program + "</td></tr>" +
    "<tr><td>Semester</td><td>" + s.semester + "</td></tr>";
}

function tickClock() {
  const now = new Date();
  $("clock").textContent = now.toLocaleDateString() + "  " + now.toLocaleTimeString();
}
tickClock();
setInterval(tickClock, 1000);

/* =====================================================
   ENROLLED SUBJECTS
   ===================================================== */
function renderCourses() {
  const grid = $("courseGrid");
  grid.innerHTML = "";
  let credits = 0;

  current.courses.forEach(function (c) {
    const info = catalog[c[0]];
    credits += info.credit;
    const card = document.createElement("div");
    card.className = "course-card";
    card.innerHTML =
      "<h4>" + info.name + "</h4>" +
      "<p>Code: " + c[0] + "</p>" +
      "<p>Teacher: " + info.teacher + "</p>" +
      "<p>Credit hours: " + info.credit + "</p>" +
      '<span class="tag">Enrolled</span>';
    grid.appendChild(card);
  });

  $("courseSummary").textContent =
    current.courses.length + " subjects, " + credits + " credit hours this semester.";
}

/* =====================================================
   FEES AND FINE
   ===================================================== */
function renderFees() {
  const s = current;
  const due = s.feeTotal - s.feePaid;
  const percent = Math.round((s.feePaid / s.feeTotal) * 100);

  $("feeStats").innerHTML =
    stat("Total semester fee", money(s.feeTotal)) +
    stat("Fee paid", money(s.feePaid), "good") +
    stat("Fee remaining", money(due), due === 0 ? "good" : "bad") +
    stat("Unpaid fine", money(unpaidFine(s)), unpaidFine(s) === 0 ? "good" : "warn");

  $("feeLabel").textContent = percent + "% of the semester fee is paid";
  $("feeBar").dataset.width = percent;

  const body = $("fineBody");
  body.innerHTML = "";

  if (s.fines.length === 0) {
    body.innerHTML = '<tr><td colspan="4" class="good">No fines on your record.</td></tr>';
    return;
  }

  s.fines.forEach(function (f, index) {
    const row = document.createElement("tr");
    row.innerHTML =
      "<td>" + f.reason + "</td><td>" + f.date + "</td><td>" + money(f.amount) + "</td>" +
      "<td>" + (f.paid
        ? '<span class="good">Paid</span>'
        : '<button class="pay-btn" data-index="' + index + '">Pay now</button>') + "</td>";
    body.appendChild(row);
  });

  body.querySelectorAll(".pay-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      const f = current.fines[btn.dataset.index];
      f.paid = true;
      $("fineMsg").textContent = "Payment received for: " + f.reason + " (" + money(f.amount) + ").";
      $("fineMsg").className = "msg good";
      renderFees();
      renderDashboard();
      animateFeeBar();
    });
  });
}

function animateFeeBar() {
  const bar = $("feeBar");
  bar.style.width = "0";
  setTimeout(function () { bar.style.width = (bar.dataset.width || 0) + "%"; }, 50);
}

/* =====================================================
   ATTENDANCE
   ===================================================== */
function renderAttendance() {
  const body = $("attBody");
  body.innerHTML = "";

  current.courses.forEach(function (c) {
    const info = catalog[c[0]];
    const pct = (c[1] / info.held) * 100;
    const row = document.createElement("tr");
    row.innerHTML =
      "<td>" + info.name + "</td><td>" + info.held + "</td><td>" + c[1] + "</td>" +
      '<td class="' + (pct < 75 ? "bad" : "good") + '">' + pct.toFixed(1) + "%</td>";
    body.appendChild(row);
  });

  const overall = overallAttendance(current);
  const el = $("attSummary");
  el.textContent = "Overall attendance: " + overall.toFixed(1) + "%. " +
    (overall < 75 ? "Warning: below the 75% requirement." : "You meet the 75% requirement.");
  el.className = "msg " + (overall < 75 ? "bad" : "good");
}

/* =====================================================
   RESULTS
   ===================================================== */
function renderResults() {
  const body = $("resBody");
  body.innerHTML = "";

  current.courses.forEach(function (c) {
    const info = catalog[c[0]];
    const g = gradeFor(c[2]);
    const failed = g.grade === "F";
    const row = document.createElement("tr");
    row.innerHTML =
      "<td>" + info.name + "</td><td>" + c[2] + "</td>" +
      '<td class="' + (failed ? "bad" : "good") + '">' + g.grade + "</td>" +
      "<td>" + g.points.toFixed(1) + "</td>" +
      '<td class="' + (failed ? "bad" : "good") + '">' + (failed ? "Fail" : "Pass") + "</td>";
    body.appendChild(row);
  });

  const el = $("gpa");
  el.textContent = "Semester GPA: " + calcGPA(current).toFixed(2) + " out of 4.00";
  el.className = "msg good";
}

/* =====================================================
   AUTO LOGIN AFTER PAGE REFRESH (same browser tab)
   ===================================================== */
try {
  const saved = sessionStorage.getItem("portalUser");
  if (saved) {
    const s = students.find(function (x) { return x.id === saved; });
    if (s) { current = s; openPortal(); }
  }
} catch (e) {}
