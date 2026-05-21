# xpaths.py

URL = "https://fms-staging.hypernymbiz.com/"

# Login Page
EMAIL_XPATH = "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/div[1]/input"
PASSWORD_XPATH = "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/div[2]/div[1]/input"
VIEW_PASSWORD_CLASS = "ion-eye-disabled"
CHECKBOX_ID = "inputCheckbox"
SIGN_IN_XPATH = "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/button"
SKIP_FOR_NOW_XPATH = "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/button[2]"

loader_selectors = "//div[contains(@class, 'default-loader')]", "//div[contains(@class, 'loader')]"

# Dashboard
DASHBOARD_CLASS = "mat-list-item-content"
OVERALL_DASHBOARD_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[1]/div/span[1]/span/a/span"
FLEET_DASHBOARD_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[1]/div/span[2]/span/a/span"
DRIVER_DASHBOARD_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[1]/div/span[5]/span/a/span"
MAINTENANCE_DASHBOARD_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[1]/div/span[5]/span/a/span/span[3]"

# Fleet Module
FLEETS_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[3]/a/span/span[3]"
RTT_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[3]/div/span[1]/span/a/span/span[3]"
PLAYBACK_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[3]/div/span[2]/span/a/span/span[3]"
MANAGE_FLEET_XPATH = "//span[text()='Manage Fleets']"
MANAGE_ZONES_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[3]/div/span[3]/span/a/span/span[3]"

# DRIVERS
DRIVER_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[5]/a/span/span[3]"
#ManageDRIVERS_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[5]/div/span[1]/span/a/span/span[3]"
#ManageShifts_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[5]/div/span[2]/span/a/span/span[3]"
#ManageJOBS_XPATHS = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[5]/div/span[3]/span/a/span/span[3]"
#Jobs_Schedule_XPATH = ""
selectbirthdate = "/html/body/ngb-modal-window/div/div/app-driver-form/div[2]/form/div[1]/div/div[3]/div/p-calendar/span/div/div/div[2]/table/tbody/tr[2]/td[3]/a"
VehicleAllocation_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[5]/div/span[5]/span/a/span/span[3]"
ShiftAllocation_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[5]/div/span[6]/span/a/span/span[3]"
Fuel_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[5]/div/span[7]/span/a/span/span[3]"
Locations_XPATH = "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/span[5]/div/span[9]/span/a/span/span[3]"

# Fleet Management
FLeet_filter_xpath = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[2]/div/div/div/div/div/div/a"
xpath_for_AddVehicleButton = "/html/body/ngb-popover-window/div[2]/div[2]/div[1]/button"
xpath_for_RegNumber = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[1]/div/div/input"
xpath_for_EngineNumber = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[2]/div/div/input"
xpath_for_ChasisNumber = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[3]/div/div/input"
xpath_for_Make = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[4]/div/div/input"
xpath_for_Model = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[5]/div/div/input"
xpath_for_Year = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[6]/div/div/input"
xpath_for_Color = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[7]/div/div/input"
xpath_for_ODO = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[8]/div/input"
xpath_for_EngineCapacity = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[9]/div/input"
xpaths_for_wheels = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[10]/div/input"
xpath_for_FuelTankCapacity = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[11]/div/input"
xpath_for_typeofPurchase = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[12]/div/select"
selectPurchase_dropdown = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[12]/div/select/option[3]"
xpath_for_TypeofVehicle = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[13]/div/select"
select_vehicledropdown = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[13]/div/select/option[2]"
xpath_for_deviceAttached = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[14]/div/p-dropdown/div/div[2]/span"
selectDevice_Dropdown = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[14]/div/p-dropdown/div/div[4]/div[2]/ul/p-dropdownitem[1]"
xpath_for_DateDropdown = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[16]/div/p-calendar/span/input"
xpath_for_selectDate = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[16]/div/p-calendar/span/div/div/div[2]/table/tbody/tr[1]/td[4]/a"
xpath_for_speedcheckbox = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[2]/fieldset/div[1]/div/div/div/div/div"
xpath_for_speedLimit = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[2]/fieldset/div[1]/div/div/div[2]/div/input"
xpath_for_HA = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[2]/fieldset/div[2]/div/div[1]/div"
xpath_for_HB = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[2]/fieldset/div[2]/div/div[2]/div"
xpath_for_ST = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[2]/fieldset/div[2]/div/div[4]/div"
xpath_for_SaveButton = "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[3]/button[2]"
Succesfull_creation = "/html/body/div[8]/div/div[6]/button[1]"

# Route & Dispatch Module
routedispatch = "/html[1]/body[1]/app-root[1]/div[2]/app-dashboard[1]/div[1]/app-sidebar[1]/mat-sidenav-container[1]/mat-sidenav[1]/div[1]/mat-nav-list[1]/div[1]/div[4]/a[1]/span[1]"
addroute_Button = "//body/ngb-popover-window[@id='ngb-popover-1']/div[2]/div[2]/button[1]"

# Route Planner XPaths
ROUTE_PLANNER_XPATH = "//span[@class='site-menu-title-child'][normalize-space()='Route Planner']"
ROUTE_PLANNER_ALT_XPATH = "//span[contains(text(), 'Route Planner')]"
TOTAL_DELIVERIES_XPATH = "//div[normalize-space()='Total Deliveries']"
FILTER_BUTTON_XPATH = "//a[@class='btn btn-primary btn-xs w-28 h-28 fs-16 p-0']"
CREATE_ROUTE_PLAN_XPATH = "//button[contains(@class, 'btn') and contains(text(), 'Create Route Plan')]"
CREATE_ROUTE_PLAN_ALT_XPATH = "//button[normalize-space()='Create Route Plan']"

# Route Creation Form XPaths
ROUTE_NAME_INPUT_XPATH = "//input[@placeholder='Please Enter Name of Route']"
LOCATION_SEARCH_XPATH_TEMPLATE = "//input[@placeholder='Search Location']"
LOCATION_SUGGESTION_XPATH = "//div[contains(@class, 'pac-container')]//div[contains(@class, 'pac-item')][1]"
LOCATION_SUGGESTION_ALT_XPATH = "//div[@class='pac-item'][1]"
DELIVERY_SIZE_INPUT_XPATH = "//input[@placeholder='Ton']"
ADD_STOP_BUTTON_XPATH = "//button[normalize-space()='Add Stop']"
ADD_STOP_ALT_XPATH = "//button[contains(text(), 'Add Stop')]"
OPTIMIZE_DROPDOWN_XPATH = "//select[@formcontrolname='optimize_by']"
OPTIMIZE_DROPDOWN_ALT_XPATH = "//select[@name='optimize_by']"
DISTANCE_OPTION_XPATH = "//select[@class='form-control custom-select ng-pristine ng-valid ng-touched']"
DISTANCE_OPTION_ALT_XPATH = "//option[contains(text(), 'Time')]"
SAVE_BUTTON_XPATH = "//button[normalize-space()='Save']"
SAVE_ALT_XPATH = "//button[contains(text(), 'Save')]"
OK_BUTTON_XPATH = "//button[normalize-space()='OK']"
OK_ALT_XPATH = "//button[contains(text(), 'OK')]"

# Route Dispatch XPaths
DISPATCH_BUTTON_XPATH = "//td[contains(text(), 'Islamabad')]/following-sibling::td//button[contains(text(), 'Dispatch')]"
DISPATCH_ALT_XPATH = "//tr[td[contains(text(), 'Islamabad')]]//button[contains(text(), 'Dispatch')]"
DISPATCH_ALT2_XPATH = "//a[contains(text(), 'Islamabad')]/ancestor::tr//button[contains(text(), 'Dispatch')]"
CONFIRM_ROUTE_PLAN_XPATH = "//h3[contains(text(), 'Confirm Route Plan')]"
CONFIRM_ROUTE_PLAN_ALT_XPATH = "//div[contains(text(), 'Confirm Route Plan')]"
CALCULATE_BUTTON_XPATH = "//button[normalize-space()='Calculate']"
CALCULATE_ALT_XPATH = "//button[contains(text(), 'Calculate')]"
CALCULATE_INPUT_XPATH = "//input[@type='button' and @value='Calculate']"
FINAL_DISPATCH_XPATH = "//div[contains(@class, 'modal-footer')]//button[contains(text(), 'Dispatch')]"
FINAL_DISPATCH_ALT_XPATH = "//button[contains(text(), 'Dispatch')]"

# Logout
LOGOUT_BUTTON_XPATH = "/html/body/div[1]/div/header/nav/div/div/div[3]/form/ul/li[2]/button"