// Output Box

const output = document.getElementById("output");


// ------------------------------
// Resume Analysis
// ------------------------------

document.getElementById("resumeBtn").addEventListener("click", async () => {

    const resume = document.getElementById("resume").files[0];

    if (!resume) {
        alert("Please upload a resume.");
        return;
    }

    output.innerHTML = "Analyzing Resume...";

    const formData = new FormData();
    formData.append("resume", resume);

    const response = await fetch("/resume", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    output.innerHTML = data.message;

});


// ------------------------------
// Roadmap Generator
// ------------------------------

document.getElementById("roadmapBtn").addEventListener("click", async () => {

    const skills = document.getElementById("skills").value;

    const goal = document.getElementById("goal").value;

    output.innerHTML = "Generating Roadmap...";

    const response = await fetch("/roadmap", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            skills: skills,

            goal: goal

        })

    });

    const data = await response.json();

    output.innerHTML = data.message;

});


// ------------------------------
// Interview Questions
// ------------------------------

document.getElementById("interviewBtn").addEventListener("click", async () => {

    const skills = document.getElementById("skills").value;

    const goal = document.getElementById("goal").value;

    output.innerHTML = "Generating Interview Questions...";

    const response = await fetch("/interview", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            skills: skills,

            goal: goal

        })

    });

    const data = await response.json();

    output.innerHTML = data.message;

});


// ------------------------------
// Project Recommendations
// ------------------------------

document.getElementById("projectBtn").addEventListener("click", async () => {

    const skills = document.getElementById("skills").value;

    const goal = document.getElementById("goal").value;

    output.innerHTML = "Finding Best Projects...";

    const response = await fetch("/projects", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            skills: skills,

            goal: goal

        })

    });

    const data = await response.json();

    output.innerHTML = data.message;

});


// ------------------------------
// Company Matcher
// ------------------------------

document.getElementById("companyBtn").addEventListener("click", async () => {

    const skills = document.getElementById("skills").value;

    const goal = document.getElementById("goal").value;

    const projects = document.getElementById("projects").value;

    output.innerHTML = "Matching Companies...";

    const response = await fetch("/companies", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            skills: skills,

            goal: goal,

            projects: projects

        })

    });

    const data = await response.json();

    output.innerHTML = data.message;

});