const modal = new bootstrap.Modal('#open_modal')
const honap_form = document.querySelector(".honap")
function kimutatas(tipus) {
    modal.show()
    var btn = document.querySelector(".general")
    btn.id = tipus
    honap_form.innerHTML = ""
    if (tipus == "arany") {
        honap_form.innerHTML =
            `
        <form>
            <label>Válasszon hónapot</label>
            <select class="form-select" aria-label="Default select example">
                <option selected value="jan">Január</option>
                <option value="feb">Február</option>
                <option value="marc">Március</option>
                <option value="apr">Április</option>
                <option value="maj">Május</option>
                <option value="jun">Június</option>
                <option value="jul">Július</option>
                <option value="aug">Augusztus</option>
                <option value="szept">Szeptember</option>
                <option value="okt">Október</option>
                <option value="nov">November</option>
                <option value="dec">December</option>
            </select>
        </form>
        `
    }
}