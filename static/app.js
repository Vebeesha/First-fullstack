async function viewResult() {

    const id = document.getElementById("idValue").value;

    const response = await fetch(`/student/${id}`);

    const student = await response.json();

    document.getElementById("result").textContent =
        student.name + " - " + student.marks;
}
