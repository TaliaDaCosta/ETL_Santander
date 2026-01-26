```bash
#!/bin/bash
# Script para provisionar recursos AWS para farmácia

# Variáveis
AMI_ID="ami-0abcdef1234567890"
INSTANCE_TYPE="t3.medium"
KEY_NAME="minha-chave-ec2"
SECURITY_GROUP="default"
BUCKET_NAME="farmacia-aws-bucket"
REGION="us-east-1"
SUBNET_ID="subnet-12345678"

echo "🚀 Iniciando provisionamento AWS..."

# EC2 Spot Instance
echo "Criando Spot Instance..."
aws ec2 request-spot-instances \
    --spot-price "0.03" \
    --instance-count 1 \
    --type "one-time" \
    --launch-specification "{
        \"ImageId\":\"$AMI_ID\",
        \"InstanceType\":\"$INSTANCE_TYPE\",
        \"KeyName\":\"$KEY_NAME\",
        \"SecurityGroups\":[\"$SECURITY_GROUP\"]
    }"

# S3 Glacier
echo "Criando bucket S3..."
aws s3api create-bucket --bucket $BUCKET_NAME --region $REGION

echo "Ativando criptografia..."
aws s3api put-bucket-encryption --bucket $BUCKET_NAME \
    --server-side-encryption-configuration '{
        "Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]
    }'

echo "Configurando ciclo de vida para Glacier..."
aws s3api put-bucket-lifecycle-configuration --bucket $BUCKET_NAME \
    --lifecycle-configuration '{
        "Rules":[{"ID":"MoveToGlacier","Prefix":"","Status":"Enabled","Transitions":[{"Days":30,"StorageClass":"GLACIER"}]}]
    }'

# Auto Scaling
echo "Criando Launch Configuration..."
aws autoscaling create-launch-configuration \
    --launch-configuration-name farmacia-launch-config \
    --image-id $AMI_ID \
    --instance-type $INSTANCE_TYPE \
    --key-name $KEY_NAME \
    --security-groups $SECURITY_GROUP

echo "Criando Auto Scaling Group..."
aws autoscaling create-auto-scaling-group \
    --auto-scaling-group-name farmacia-asg \
    --launch-configuration-name farmacia-launch-config \
    --min-size 1 \
    --max-size 5 \
    --desired-capacity 2 \
    --vpc-zone-identifier $SUBNET_ID

echo "✅ Provisionamento concluído!"