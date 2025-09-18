# Serverless + AI
## Using AWS SAM and Amazon Bedrock

### Pre-requisites
1. AWS CLI: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html
2. SAM CLI: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html

### Step by Step
1. Create an IAM user with access key.
2. Use your access key credentials for confguring your AWS CLI.
```bash
aws configure
```
3. Build your sam application.
```bash
sam build
```
4. Deploy your sam application.
```bash
sam deploy --guided
```
5. Substitute your API endpoint to your html code.
```javascript
const API_URL = "https://xxxxxx.execute-api.us-west-2.amazonaws.com/";
```
6. Upload your index.html to the S3 bucket.
```bash
aws s3 cp web/index.html s3://<BUCKET_NAME>/index.html
```
7. Access your client using your Bucket URI.
