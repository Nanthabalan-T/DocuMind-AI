document.getElementById("askBtn").addEventListener(
    "click",
    async function (event) {

        event.preventDefault();

        const question =
            document.getElementById("question").value;

        if (!question.trim()) {

            document.getElementById("answer").innerHTML =
                "Please enter a question";

            return;
        }

        document.getElementById("answer").innerHTML =
            "Generating answer...";

        try {

            const response = await fetch(
                "http://127.0.0.1:8000/ask",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        question: question
                    })
                }
            );

            const data = await response.json();

            let output =
                "<h3>Answer</h3>" +
                data.answer;

            output +=
                "<h3>Source Chunks</h3>";

            for (let i = 0; i < data.sources.length; i++) {

                output +=
                    "<div style='background:#f0f0f0;padding:10px;margin:10px 0;border-radius:8px;'>"
                    + data.sources[i]
                    + "</div>";
            }

            document.getElementById("answer").innerHTML =
                output;

        } catch (error) {

            document.getElementById("answer").innerHTML =
                "Error connecting to API";

            console.log(error);
        }
    }
);