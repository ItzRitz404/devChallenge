function clearTaskDetails () {
    document.getElementById("task-details").innerHTML = "";
}

function clearMessage () {
    document.getElementById("message").innerHTML = "";
}


function clearTask () {
    document.getElementById("title").value = "";
    document.getElementById("description").value = "";
    document.getElementById("status").value = "";
    document.getElementById('duetime').value ="";
}

function createTaskFunction() {
    var title = document.getElementById("title").value;
    var description = document.getElementById("description").value;
    var status = document.getElementById("status").value;
    var due_datetime = document.getElementById('duetime').value;

    clearMessage();

    var data = {
        title: title,
        description: description,
        status: status,
        due_datetime: due_datetime
    }

    fetch("http://127.0.0.1:5000/api/createtask", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(data)
    })

    .then(function(response) {
        return response.json().then(function(data) {
            return {
                ok: response.ok,
                data: data
            };
        });
    })

    .then(function(result) {
        if (result.ok) {
            var task = result.data.task;
    
            var text = `
                <h3>${result.data.message}</h3>
                <p><strong>Title:</strong> ${task.title}</p>
                <p><strong>Description</strong> ${task.description || "None"}</p>
                <p><strong>Status:</strong> ${task.status} </p>
                <p><strong>Due:</strong> ${task.due_datetime} </p>
                <button onclick="clearTaskDetails()">ok</button>
                `;
        
            document.getElementById("task-details").innerHTML = text;
            clearTask();
        } else {
            document.getElementById("message").textContent = result.data.error;
        }
    })
    .catch(function(error) {
        switch(true) {
            case (!title):
                document.getElementById("message").textContent = "Title is required";
                return;
            case (!status):
                document.getElementById("message").textContent = "Status is required";
                return;
            case (!due_datetime):
                document.getElementById("message").textContent = "Due date/time is required";
                return;
            case (_):
                return;
        }
        
    });
}