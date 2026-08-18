class Member:
    def __init__(self, member_id, name, age, email, phone, join_date, membership_type):
        self.member_id = member_id
        self.name = name
        self.age = age
        self.email = email
        self.phone = phone
        self.join_date = join_date
        self.membership_type = membership_type

    def to_dict(self):
        return {
            "MemberID": self.member_id,
            "Name": self.name,
            "Age": self.age,
            "Email": self.email,
            "Phone": self.phone,
            "JoinDate": self.join_date,
            "MembershipType": self.membership_type
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["MemberID"], data["Name"], int(data["Age"]), data["Email"],
            data["Phone"], data["JoinDate"], data["MembershipType"]
        )

    def __str__(self):
        return f"{self.member_id} | {self.name} | {self.membership_type} | Joined: {self.join_date}"