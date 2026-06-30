async function analyzeJob() {

    const jobText = document.getElementById("jobInput").value.trim();
    const errorBox = document.getElementById("errorBox");

    if (!jobText) {

        errorBox.textContent = "⚠ Please paste a job description.";

        errorBox.classList.add("visible");

        return;

    }

    errorBox.classList.remove("visible");

    document.getElementById("loading").classList.add("visible");

    document.getElementById("results").classList.remove("visible");

    document.getElementById("analyzeBtn").disabled = true;

    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                job_text: jobText

            })

        });

        const data = await response.json();

        if (data.error) {

            errorBox.textContent = "⚠ " + data.error;

            errorBox.classList.add("visible");

            return;

        }

        renderResult(data);

    }

    catch (err) {

        console.error(err);

        errorBox.textContent =

            "⚠ Unable to analyze the job posting. Please try again.";

        errorBox.classList.add("visible");

    }

    finally {

        document.getElementById("loading").classList.remove("visible");

        document.getElementById("analyzeBtn").disabled = false;

    }

}

function renderResult(data) {

    const isFake = data.prediction === "Fake";

    const verdictCard = document.getElementById("verdictCard");

    verdictCard.className =

        "verdict-card " + (isFake ? "fake" : "real");

    document.getElementById("verdictIcon").textContent =

        isFake ? "⚠️" : "✅";

    document.getElementById("verdictLabel").textContent =

        isFake ?

        "Potential Fake Job Posting"

        :

        "Likely Genuine Job Posting";

    document.getElementById("verdictSub").textContent =

        isFake ?

        "This posting contains patterns commonly found in fraudulent recruitment advertisements. Please verify the employer before applying."

        :

        "This posting appears to contain characteristics commonly seen in legitimate job advertisements.";

    document.getElementById("realValue").textContent =

        data.real_confidence + "%";

    document.getElementById("fakeValue").textContent =

        data.fake_confidence + "%";

    document.getElementById("realBar").style.width =

        data.real_confidence + "%";

    document.getElementById("fakeBar").style.width =

        data.fake_confidence + "%";

    const confidence =

        isFake ?

        data.fake_confidence :

        data.real_confidence;

    document.getElementById("confidencePercent").textContent =

        confidence + "%";

    const mainBar = document.getElementById("confidenceBarMain");

    mainBar.style.width = confidence + "%";

    mainBar.style.background =

        isFake ?

        "linear-gradient(90deg,#ef4444,#f87171)"

        :

        "linear-gradient(90deg,#3ddc97,#6ee8b3)";

    const flagsList = document.getElementById("flagsList");

    const noFlags = document.getElementById("noFlagsMsg");

    if (data.red_flags && data.red_flags.length > 0) {

        flagsList.innerHTML = "";

        data.red_flags.forEach(flag => {

            const li = document.createElement("li");

            li.textContent = flag;

            flagsList.appendChild(li);

        });

        flagsList.style.display = "block";

        noFlags.style.display = "none";

    }

    else {

        flagsList.style.display = "none";

        noFlags.style.display = "block";

    }

    document.getElementById("results").classList.add("visible");

    document.getElementById("results").scrollIntoView({

        behavior: "smooth",

        block: "start"

    });

}

function resetApp() {

    document.getElementById("jobInput").value = "";

    document.getElementById("results").classList.remove("visible");

    document.getElementById("errorBox").classList.remove("visible");

    window.scrollTo({

        top: 0,

        behavior: "smooth"

    });

}

/* ---------- Sample Genuine Job ---------- */

function loadRealExample() {

document.getElementById("jobInput").value =

`Software Engineer Intern

Company: ABC Technologies Pvt Ltd

Location: Chennai

Responsibilities:
Develop and maintain web applications.
Work with Python, SQL and Git.
Collaborate with senior developers.
Participate in code reviews.

Requirements:
Bachelor's degree in Computer Science or related field.
Knowledge of Python.
Good communication skills.

Selection Process:
Online Coding Assessment
Technical Interview
HR Interview

Stipend:
₹15,000 per month

Benefits:
Internship Certificate
Flexible Work Hours
Mentorship Program`;

}

/* ---------- Sample Fake Job ---------- */

function loadFakeExample() {

document.getElementById("jobInput").value =

`URGENT HIRING!!

Earn ₹1,00,000 every week from home.

No interview.

No qualifications required.

Pay ₹2,999 registration fee today.

Guaranteed income.

Immediate joining.

Contact us only through WhatsApp.`;

}