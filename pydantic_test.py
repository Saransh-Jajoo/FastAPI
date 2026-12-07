from pydantic import BaseModel, Field, EmailStr, AnyUrl, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

class Address(BaseModel):
    street: str
    city : str
    state: str
    pincode : Annotated[int, Field(gt = 100000 , lt = 999999)]


class Land_data(BaseModel):

    land_id : Annotated[int, Field(gt = 100, lt = 200 , description = "Land ID")] 
    email : EmailStr
    Insta_post_url : AnyUrl
    price_inr : Annotated[int, Field(gt = 10000 , description = "Price in INR")]
    title : str
    area_mtr2 : Annotated[float, Field(gt = 100, lt = 20000 , description = "Area in square meters")]
    features : Annotated[Optional[List[str]] , Field(default = None, description = "Features of Land", min_length = 1)] # Optional used for Keeping the field optional because the fields is pydantic model are bydefault compulsary and value set to None that it will have value None if not Given
    is_available : Annotated[bool, Field(default = True)]
    Seller_Phone : Annotated[int, Field(gt =999999999 , lt = 10000000000 ,  description = "Seller Phone Number")] #For 2 factor auth like the it should verify the dict and the stored values as str and str for keys too
    address : Address


    @model_validator(mode = "after")
    def premium_email(cls,model):
        premium_email = ["seller.com" , "hdfc.com", "doctor.com"]
        domain_value = model.email.split("@")[-1]
        if domain_value not in premium_email:
            model.price_inr = int(model.price_inr *1.2)

    @computed_field
    @property
    def land_type(self) -> str:
        if self.price_inr > 10000000:
            return "Premium"
        else:
            return "Regular"


    @field_validator("area_mtr2")
    @classmethod
    def area_mtr2_type(cls,value):
        if value > 1000:
            print("Large Land")
        else:
            print("Small Land")
        return value


def insert_land_records(land:Land_data):
    print(land.land_id)
    print(land.price_inr)
    print(land.title)
    print(land.features)
    print(land.land_type)
    print(land.address.state)
    print("inserted into database")

Address1 = {"street": "102C" , "city" : "Kolhapur", "state" : "Maharashtra", "pincode" : 416115}
Address_record = Address(**Address1)

land1 = {
    "land_id" : 101,
    "email" : "abs@gmail.com",
    "Insta_post_url" : "https://www.instagram.com/abs",
    "price_inr" : 1000000000,
    "title" : "Best plot in Kolhapur",
    "area_mtr2" : 1000,
    "features" : ["Water", "Electricity", "Road"],
    "Seller_Phone" : 9876543210,
    "address" : Address_record
}


land_record1 = Land_data(**land1)

insert_land_records(land_record1)

data1 = land_record1.model_dump()

print(data1)
print(type(data1))
