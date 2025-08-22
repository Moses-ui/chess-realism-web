const fen = document.querySelector("input");
const boardSvg = document.getElementById("board_svg");
const result = document.getElementById("result");
const baseUrl = "127.0.0.1:8000";
const urls = {
    "svg": "board-svg",
    "prediction": "model-prediction"
}

fen.addEventListener("keydown", e => {
    if (e.key == "Enter") {
        updateSvg(fen.value);
        updatePrediction(fen.value);
    }
})

const updateSvg = (fen) => {
    fetch(`http://${baseUrl}/${urls.svg}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json" 
        },
        body: JSON.stringify({"fen": fen})
    }).then(res => {
        return res.text()
    }).then(svg => {
        svg = svg.replaceAll("\&quot;", "");
        svg = svg.replaceAll("\\\"", "\"");
        svg = svg.slice(1, -1);
        boardSvg.innerHTML = svg;
    }).catch(err => {
        console.log(err);
    });
}

const updatePrediction = (fen) => {
    fetch(`http://${baseUrl}/${urls.prediction}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json" 
        },
        body: JSON.stringify({"fen": fen})
    }).then(res => {
        return res.text()
    }).then(res => {
        res = res.slice(1, -1);
        result.innerText = `This is ` + res;
    }).catch(err => {
        console.log(err);
    })
}