from fastapi import FastAPI, Path
from fastapi.params import Query
from pydantic import BaseModel, Field

app = FastAPI()

from pydantic import BaseModel, Field


class WithdrawDTO(BaseModel):
    # 1. 提现的用户ID：整数类型，必填，必须大于 0
    user_id: int = Field(gt= 0,description='用户id' )
     # 2. 提现金额：浮点数类型，必填，在 100 到 50000 之间
    amount: float = Field(gt=100, lt=50000,description='提现金额' )
   # 3. 支付密码：字符串类型，必填，6位纯数字 (提示：pattern=r"^\d{6}$")
    pay_password: str = Field(pattern=r"^\d{6}$",description='支付密码' )
   # 4. 提现备注：字符串类型，选填，最多 30 个字
    remark: str = Field(None, min_length= 1, max_length=30,description='提现备注')

@app.post("/banks/{bank_code}/withdraw")
def queryAccount(
        bank_code: str = Path(ge = 0,max_length=4,min_length=4,description='银行编号'),
        operator_id :int = Query(gt=100,description='操作员id'),
        withdraw: WithdrawDTO = None
):
    return {
        'code' : 200,
        'message' : 'success',
        'data' : {
            'bank_code' : bank_code,
            'operator_id' : operator_id,
            'withdraw' : withdraw
        }
    }