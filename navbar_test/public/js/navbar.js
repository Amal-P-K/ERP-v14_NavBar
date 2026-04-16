$(document).ready(function () {

    function add_company_name() {
        let company = frappe.defaults.get_default("company");

        if (!company) return;

        if ($("#company-name").length === 0) {
            $(".navbar .navbar-brand").after(
                `<span id="company-name" style="
                    margin-left: 15px; 
                    font-weight: bold;
                    font-size: 14px;
                ">
                    ${company}
                </span>`
            );  
        } else {
            $("#company-name").text(company);
        }
    }

    
    setTimeout(add_company_name, 500);

    
    $(document).on("click", function () {
        setTimeout(add_company_name, 500);
    });

});