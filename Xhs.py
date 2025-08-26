from pydantic import  BaseModel ,Field
from typing import List
class XhsContent(BaseModel):
    title:List[str] = Field(...,description="小红书标题" ,min_items=5, max_items=5)
    script:str = Field(...,description="小红书文案")