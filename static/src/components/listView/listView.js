/** @odoo-module **/

import { Component, useState,onWillUnmount,useRef } from "@odoo/owl"; // ضفنا onWillStart عشان تحمل الداتا قبل الرندر
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks"; // تصحيح الاسم والمسار
import { FormView } from "@app_one/components/formView/formView";


export class ListViewAction extends Component {
    static template="app_one.ListView";
    static components={FormView};

    setup() {
        this.orm = useService("orm"); 
        this.rpc = useService("rpc"); 
        this.state=useState({
            records:[],
            ShowCreateForm: false,

        }); // بنبدأ بمصفوفة فاضية
        

        this.loadRecords();

        this.interval_id = setInterval(() => {this.loadRecords();}, 3000);

        this.OnRecordCreated=this.OnRecordCreated.bind(this);

        onWillUnmount(()=>{clearInterval(this.interval_id)});
    }

    // async loadRecords() {
    //     try {
    //         // searchRead بتاخد (model, domain, fields)
    //         const res = await this.orm.searchRead('property', [], []);
    //         console.log("Records Loaded:", res);
    //         this.state.records = res;
    //     } catch (error) {
    //         console.error("ORM Error:", error);
    //     }
    // }

       async loadRecords(){
        const res=await this.rpc("/web/dataset/call_kw/",{
            model:"property",
            method:"search_read",
            args:[[]],
            kwargs:{fields:["name","postcode","date_availability"],
                //context: { active_test: false }
                
            }
        });
        console.log(res);
        this.state.records=res;

       }

      async CreateRecord() {
        try {
            await this.rpc("/web/dataset/call_kw/", {
                model: "property",
                method: "create",
                // لاحظ القوسين [[ ]] عشان أودو بيفهم الـ args كـ list of lists في الـ create
                args: [[{
                    name: "New_Property",
                    postcode: "123545",
                    date_availability: "2026-04-24",
                    
                }]],
                kwargs: {},
            });
            //console.log("تمت الإضافة بنجاح!");
            
            // تحديث لحظي للجدول بدل ما نستنى الـ 3 ثواني بتوع التايمر
            this.loadRecords(); 
        } catch (error) {
            console.error("فشل في الإضافة:", error);
        }
    }

    async DeleteRecord(record_id){
        await this.rpc("/web/dataset/call_kw/", {
            model:'property',
            method:'unlink',
            args:[[record_id]],
            kwargs:{}
        })
        this.loadRecords();


    }

    async toggleCreateForm(){
        console.log("inside createFrom method");
        this.state.ShowCreateForm= !this.state.ShowCreateForm;
        console.log(this.state.ShowCreateForm);
    }

    async OnRecordCreated(){
        this.loadRecords();
        this.state.ShowCreateForm=false;

    }
}


// السطر ده هو اللي بيربط الـ Action بالـ XML
registry.category("actions").add("app_one.action.list_view", ListViewAction);