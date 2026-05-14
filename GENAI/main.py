import boto3
import json
import os
REGION = "ap-south-1"
MODEL_ARN ="arn:aws:bedrock:ap-south-1::foundation-model/meta.llama3-8b-instruct-v1:0"
KNOWLEDGE__BASE_ID = "VNQSHSQGEU"
# intialise the bedrock-agent-runtime client
client = boto3.client('bedrock-agent-runtime', region_name=REGION)

response = client.retrieve_and_generate(
    input = {
        "text":"what is Dsona's refund policy?"
    },
    retrieveAndGenerateConfiguration= {
        "type": "KNOWLEDGE_BASE",
        "knowledgeBaseConfiguration": {
                 "knowledgeBaseId": KNOWLEDGE__BASE_ID,
                 "modelArn": MODEL_ARN
        }
    }
)

#extract responserespone
print(json.dumps(response, indent=4, default=str))