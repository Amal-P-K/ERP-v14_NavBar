app_name = "navbar_test"
app_title = "Navbar Company"
app_publisher = "Amal"
app_description = "Company Name on top"
app_email = "amalpk42713@gmail.com"
app_license = "MIT"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/navbar_test/css/navbar_test.css"
# app_include_js = "/assets/navbar_test/js/navbar_test.js"
app_include_js = "/assets/navbar_test/js/navbar.js"
# include js, css files in header of web template
# web_include_css = "/assets/navbar_test/css/navbar_test.css"
# web_include_js = "/assets/navbar_test/js/navbar_test.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "navbar_test/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "navbar_test.utils.jinja_methods",
# 	"filters": "navbar_test.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "navbar_test.install.before_install"
# after_install = "navbar_test.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "navbar_test.uninstall.before_uninstall"
# after_uninstall = "navbar_test.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "navbar_test.utils.before_app_install"
# after_app_install = "navbar_test.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "navbar_test.utils.before_app_uninstall"
# after_app_uninstall = "navbar_test.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "navbar_test.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"navbar_test.tasks.all"
# 	],
# 	"daily": [
# 		"navbar_test.tasks.daily"
# 	],
# 	"hourly": [
# 		"navbar_test.tasks.hourly"
# 	],
# 	"weekly": [
# 		"navbar_test.tasks.weekly"
# 	],
# 	"monthly": [
# 		"navbar_test.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "navbar_test.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "navbar_test.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "navbar_test.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["navbar_test.utils.before_request"]
# after_request = ["navbar_test.utils.after_request"]

# Job Events
# ----------
# before_job = ["navbar_test.utils.before_job"]
# after_job = ["navbar_test.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"navbar_test.auth.validate"
# ]
