# css selectors.py

CSS_SELECTORS = {
    "Services & Staff button": 'body > app-root > div > app-main-dashboard > div > app-sidebar > div > div > div.flex.flex-col.mt-\[2vh\].sidebar-navigation.w-full.flex-grow > a:nth-child(3)',
    "Services button": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-services > div > div.flex.flex-row.justify-start.items-center.w-full.gap-2 > button.cursor-pointer.text-xs.sm\:text-sm.rounded-xl.px-2.sm\:px-2\.5.py-1.sm\:py-1\.5.transition.duration-200.z-10.bg-\[\#F0F1F3\].text-\[\#8879CA\].hover\:bg-\[\#e4e5e7\]',
    "New Service": 'body > app-root > div > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-12.mx-4.md\:px-2.md\:py-6.ng-tns-c2745892885-11.ng-trigger.ng-trigger-contentAnim > div > app-services > div > div > div.flex.flex-row.sm\:flex-row.justify-end.items-end.sm\:items-center.mb-4.gap-2 > button',
    "Service Name": '#name',
    "Category dropdown": '#category > div.ng-select-container#category > div.ng-select-container',
    "select_category": '#a1d8f0428f82-0',
    "Duration dropdown": '#duration_minutes > div.ng-select-container > div > div.ng-input > input[type=text]',
    "Duration": '#ac245c185cf0-0',
    "Price": '#price',
    "Description": '#description',
    "Save Button": 'body > app-root > div > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-12.mx-4.md\:px-2.md\:py-6.ng-tns-c2745892885-11.ng-trigger.ng-trigger-contentAnim > div > app-services > app-service-form-modal > div.fixed.inset-0.z-50.flex.items-center.justify-center.px-4.ng-tns-c3816728197-23.ng-trigger.ng-trigger-modalAnim.ng-star-inserted > div > div > form > div.flex.justify-end.mt-6.ng-tns-c3816728197-23 > button',
    "edit Service": 'body > app-root > div > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-12.mx-4.md\:px-2.md\:py-6.ng-tns-c2745892885-11.ng-trigger.ng-trigger-contentAnim > div > app-services > div > div > div.overflow-x-auto > table > tbody > tr > td.px-4.py-3.text-center > div > button:nth-child(1)',
    "update service button": 'body > app-root > div > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-12.mx-4.md\:px-2.md\:py-6.ng-tns-c2745892885-11.ng-trigger.ng-trigger-contentAnim > div > app-services > app-service-form-modal > div.fixed.inset-0.z-50.flex.items-center.justify-center.px-4.ng-tns-c3816728197-23.ng-trigger.ng-trigger-modalAnim.ng-star-inserted > div > div > form > div.flex.justify-end.mt-6.ng-tns-c3816728197-23 > button',
    "delete service button": 'body > app-root > div > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-12.mx-4.md\:px-2.md\:py-6.ng-tns-c2745892885-11.ng-trigger.ng-trigger-contentAnim > div > app-services > div > div > div.overflow-x-auto > table > tbody > tr > td.px-4.py-3.text-center > div > button:nth-child(2)',
    "delete record button": 'body > app-root > div > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-12.mx-4.md\:px-2.md\:py-6.ng-tns-c2745892885-11.ng-trigger.ng-trigger-contentAnim > div > app-services > div > app-delete-confirm-modal > div > div > div.flex.justify-end.items-center.gap-2 > button',
   # staff tab
    "staff button": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-services > div > div.flex.flex-row.justify-start.items-center.w-full.gap-2 > button.cursor-pointer.text-xs.sm\:text-sm.rounded-xl.px-2.sm\:px-2\.5.py-1.sm\:py-1\.5.transition.duration-200.z-10.bg-\[\#8879CA\].text-white.hover\:bg-\[\#7668b9\]',
    "New Staff": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-services > div > div.w-full.overflow-x-auto > div > div.flex.flex-col.sm\:flex-row.justify-between.items-start.sm\:items-center.w-full.gap-2.sm\:gap-0.mb-4 > button',
    "Staff Name": '#name',
    "Staff Email": '#email',
    "Bio/Description": '#bio',
    "appoint/day": '#max_appointments_per_day',
    "phone num": '#phoneNumber',
    "working hours": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-services > app-staff-form-modal > div.fixed.inset-0.z-50.flex.items-center.justify-center.px-4 > div > div > form > div > div:nth-child(3) > div:nth-child(1) > div.flex.flex-wrap.gap-2.border-b.border-\[\#271E4A\].py-2.cursor-pointer > div',
    "service dropdown": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-services > app-staff-form-modal > div.fixed.inset-0.z-50.flex.items-center.justify-center.px-4 > div > div > form > div > div.flex.flex-col.justify-center.items-start.w-full > div.w-9\/12.ng-untouched.ng-pristine.ng-invalid > div > div > div.relative.w-1\/3.select > ng-select > div',
    "select service": '#ac39aff6cb9a-0',
    "Save Staff": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-services > app-staff-form-modal > div.fixed.inset-0.z-50.flex.items-center.justify-center.px-4 > div > div > form > div > div.flex.justify-end.mt-6 > button',
    "scroll_container": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\\:px-4.py-6.md\\:py-14.-mt-4.md\\:-mt-\\[100px\\] > app-services > app-staff-form-modal > div.fixed.inset-0.z-50.flex.items-center.justify-center.px-4 > div > div',
    "edit staff": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-services > div > div.w-full.overflow-x-auto > div > div.overflow-x-auto > table > tbody > tr:nth-child(1) > td:nth-child(5) > div > button:nth-child(1)',
    "update staff button": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-services > app-staff-form-modal > div.fixed.inset-0.z-50.flex.items-center.justify-center.px-4.ng-star-inserted > div > div > form > div > div.flex.justify-end.mt-6 > button',
    "delete staff button": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-services > div > div.w-full.overflow-x-auto > div > div.overflow-x-auto > table > tbody > tr:nth-child(1) > td:nth-child(5) > div > button:nth-child(2)',
    "delete staff": 'body > div.swal2-container.swal2-center.swal2-backdrop-show > div > div.swal2-actions > button.swal2-confirm.bg-red-600.text-white.px-4.py-2.rounded.hover\:bg-red-700.swal2-styled',

    # chatbot selectors
    "chatbot_icon_selector": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-staff > app-chat-bot > div.fixed.bottom-8.right-10.z-50.ng-tns-c3342888835-0 > button',
    "name_selector": 'div:nth-child(1) > input',
    "email_selector": 'div:nth-child(2) > input',
    "phone_selector": 'div:nth-child(3) > input',
    "start_chat_selector": 'div.bg-white.p-4.space-y-3.text-xs.ng-tns-c3342888835-0.ng-star-inserted > button',
    #"chat_input_selector": 'textarea',
    #"send_button_selector": 'div.border-t.border-gray-200.bg-white.px-3.py-2.flex.items-center.gap-2.ng-tns-c3342888835-0.ng-star-inserted > button',
    "bot_last_message_selector": 'body > app-root > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-4.md\:px-4.py-6.md\:py-14.-mt-4.md\:-mt-\[100px\] > app-staff > app-chat-bot > div.fixed.bottom-5.right-40.z-50.max-w-full.shadow-xl.border.border-gray-200.rounded-2xl.overflow-hidden.bg-gradient-to-br.from-\[\#EFF2F6\].via-\[\#F6E3EB\].to-\[\#D5DEED\].flex.flex-col.transition-all.duration-300.ease-in-out.ng-tns-c3342888835-0.ng-star-inserted.w-\[40rem\] > div.flex-1.overflow-y-auto.p-4.space-y-2.bg-white.text-xs.text-gray-700.ng-tns-c3342888835-0.ng-star-inserted > div:nth-child(2) > div > div > div.flex.flex-col.items-start.ng-tns-c3342888835-0 > span.inline-block.bg-gray-100.px-3.py-1\.5.rounded-lg.animate-slideInLeft.ng-tns-c3342888835-0',



    # login selectors
    "email_field": 'body > app-root > div > app-login > div > div.w-full.h-\[100vh\].md\:w-\[50vw\].flex.items-center.justify-center.bg-white.p-\[4vh\].font-roboto > div > form > div:nth-child(1) > input',
    "password": 'body > app-root > div > app-login > div > div.w-full.h-\[100vh\].md\:w-\[50vw\].flex.items-center.justify-center.bg-white.p-\[4vh\].font-roboto > div > form > div:nth-child(2) > div > input',
    "login_button": 'body > app-root > div > app-login > div > div.w-full.h-\[100vh\].md\:w-\[50vw\].flex.items-center.justify-center.bg-white.p-\[4vh\].font-roboto > div > form > button',

    # Appointment selectors
    "appointments": 'body > app-root > div > app-main-dashboard > div > app-sidebar > div > div > div.flex.flex-col.mt-\[2vh\].sidebar-navigation.w-full.flex-grow > a:nth-child(2)',
    "calender_view": 'body > app-root > div > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-12.mx-4.md\:px-2.md\:py-6.ng-tns-c2745892885-1.ng-trigger.ng-trigger-contentAnim > div > app-appointment-calendar > div > nav > button.relative.pb-3.transition-all.duration-500.ease-in-out.transform.cursor-pointer.ng-tns-c929214041-4.text-base.font-semibold.text-\[\#00171F\].scale-105.after\:absolute.after\:bottom-0.after\:left-0.after\:w-full.after\:h-\[2px\].after\:bg-\[\#00171F\].after\:transition-all.after\:duration-500.after\:ease-in-out',
    "list_view": 'body > app-root > div > app-main-dashboard > div > div > div.w-full.flex-1.overflow-auto.px-12.mx-4.md\:px-2.md\:py-6.ng-tns-c2745892885-1.ng-trigger.ng-trigger-contentAnim > div > app-appointment-calendar > div > nav > button.relative.pb-3.transition-all.duration-500.ease-in-out.transform.cursor-pointer.ng-tns-c929214041-4.text-base.font-medium.text-gray-600.hover\:text-\[\#00171F\].hover\:scale-105.after\:absolute.after\:bottom-0.after\:left-0.after\:w-0.after\:h-\[2px\].after\:bg-\[\#007EA7\].hover\:after\:w-full.after\:transition-all.after\:duration-500.after\:ease-in-out',
    "subscription": 'body > app-root > div > app-main-dashboard > div > app-sidebar > div > div > div.flex.flex-col.mt-\[2vh\].sidebar-navigation.w-full.flex-grow > a:nth-child(4)',
    "earning&payouts": 'body > app-root > div > app-main-dashboard > div > app-sidebar > div > div > div.flex.flex-col.mt-\[2vh\].sidebar-navigation.w-full.flex-grow > a:nth-child(5)',
    "settings": 'body > app-root > div > app-main-dashboard > div > app-sidebar > div > div > div.flex.flex-col.mt-\[2vh\].sidebar-navigation.w-full.flex-grow > a:nth-child(6)',
    "logout": 'body > app-root > div > app-main-dashboard > div > app-sidebar > div > div > div.flex.flex-col.mt-\[2vh\].sidebar-navigation.w-full.flex-grow > button',



}
