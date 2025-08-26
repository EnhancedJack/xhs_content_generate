import os

from langchain_deepseek import ChatDeepSeek
from langchain.prompts import  ChatPromptTemplate
from prompt_template_forxhs import sys_template,user_template
from langchain.output_parsers import PydanticOutputParser
from Xhs import XhsContent
def generate_Script_Title(api_key,subject):
    #构建提示词模板
    xhs_prompt = ChatPromptTemplate.from_messages(
        [
            ('system',sys_template),
            ('human',user_template)
        ]
    )
    #配置llm
    model =  ChatDeepSeek(api_key=api_key,api_base="https://api.deepseek.com",model="deepseek-chat")

    #配置解析器
    output_parser = PydanticOutputParser(pydantic_object=XhsContent)

    #链式调用
    result  = (xhs_prompt | model | output_parser).invoke({
        "parser_instructions":output_parser.get_format_instructions(),
        "subject":subject
    })
    return result

#测试
# import os
# res = generate_Script_Title(api_key=os.environ.get("DeepSeekKey"),subject="2025年推荐的副业")
# print(res.title)
# print(res.script)
