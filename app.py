import streamlit as st
import subprocess
import paramiko
import numpy as np
import smtplib, ssl
import boto3
import cv2
import requests
import tempfile
import psutil
from PIL import Image
import pywhatkit
from botocore.exceptions import NoCredentialsError
from googlesearch import search

st.set_page_config(page_title="Devops Automation Toolkit", layout="wide")

st.markdown(
    """
    <h1 style='text-align: center; 
               font-size: 2.8em;
               color: #0A84FF;
               margin-bottom: 0;'>
            ⚡ Devops Automation Toolkit
    </h1>
    <hr style="border: 1px solid #ddd; margin: 10px 0 25px 0;">
    """,
    unsafe_allow_html=True
)


section = st.sidebar.radio(
    "📂 Navigate",
    [
        "🏠 Home", 
        "🐍 Python Automation", 
        "💻 Linux Command Center", 
        "🐳 Docker",
        "🌿 Git", 
        "☸️ Kubernetes", 
        "☁️ AWS"
    ]
)


# --------------- Home -----------------
if section == "🏠 Home":
    st.markdown("<h2 style='text-align: center; color: #4CAF50;'>⚡ Welcome to the Devops Automation Dashboard</h2>", unsafe_allow_html=True)

    st.markdown(
        """
        <p style="text-align: center; font-size: 18px; color: #cccccc;">
        A unified platform combining <b>real-time automation tools</b>, 
        <b>command centers</b>, and <b>project demos</b>.  
        Navigate through the sections above to explore various domains of DevOps and Automation.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div style="font-size: 16px; line-height: 1.8; padding-left: 20px;"> <center>
        ✅ <b>Python & Linux Tools</b> - Scripts and command execution in real-time<br>  
        🐳 <b>Dockerized Apps</b> - Run and manage containerized applications  <br>
        ☁️ <b>Cloud Automation</b> - AWS, Kubernetes & CI/CD workflows  <br>
        </div>
        """,
        unsafe_allow_html=True
    )

# ----------------- Python Automation ------------------
elif section == "🐍 Python Automation":
    st.markdown("<h2 style='text-align: center; color:#00ADB5;'> Python Automation</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-size:16px; color:#cccccc;'>Choose from powerful automation utilities below</p>", unsafe_allow_html=True)

    st.markdown("---")

    task = st.selectbox(
        " Select a task to perform:",
        [
            "Read System RAM",
            "Send WhatsApp Message",
            "Send Email (Gmail SMTP)",
            "Search Google and Show Links",
            "Generate Digital Image",
            "Swap Faces in Two Images",
        ]
    )

    st.markdown("###  Selected Task: " + task)

    # ----------------------- TASK HANDLING ------------------------ 
    if task == "Read System RAM":
        with st.container():
            st.info("Fetching system memory details...")
            ram = psutil.virtual_memory()
            col1, col2, col3 = st.columns(3)
            col1.metric(" Total RAM (GB)", f"{ram.total / (1024 ** 3):.2f}")
            col2.metric(" Available RAM (GB)", f"{ram.available / (1024 ** 3):.2f}")
            col3.metric(" RAM Usage (%)", f"{ram.percent}%")

    elif task == "Send WhatsApp Message":
        st.warning(" This opens WhatsApp Web at the scheduled time.")
        phone = st.text_input(" Recipient number (e.g. +919876543210)")
        message = st.text_area(" Enter your message")
        col1, col2 = st.columns(2)
        hour = col1.number_input(" Hour (24h format)", 0, 23, 15)
        minute = col2.number_input("⏱ Minute", 0, 59, 30)
        if st.button(" Send via WhatsApp"):
            try:
                pywhatkit.sendwhatmsg(phone, message, hour, minute, wait_time=10)
                st.success(" WhatsApp message scheduled successfully!")
            except Exception as e:
                st.error(f" Error: {e}")

    elif task == "Send Email (Gmail SMTP)":
        st.markdown(" <b>Send an Email via Gmail SMTP</b>", unsafe_allow_html=True)
        sender_email = st.text_input(" Sender Gmail (App Password Required)")
        sender_pass = st.text_input(" App Password", type="password")
        receiver_email = st.text_input(" Receiver Email")
        subject = st.text_input(" Subject")
        body = st.text_area(" Email Body")
        if st.button(" Send Email"):
            msg = f"Subject: {subject}\n\n{body}"
            try:
                context = ssl.create_default_context()
                with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                    server.login(sender_email, sender_pass)
                    server.sendmail(sender_email, receiver_email, msg)
                st.success(" Email sent successfully!")
            except Exception as e:
                st.error(f" Failed to send email: {e}")

    elif task == "Search Google and Show Links":
        query = st.text_input(" Search Google for:")
        if st.button(" Show Results"):
            try:
                results = list(search(query, num_results=5))
                st.markdown("###  Top 5 Results:")
                for r in results:
                    st.markdown(f"-  [{r}]({r})")
            except Exception as e:
                st.error(f" Google search failed: {e}")

    elif task == "Generate Digital Image":
        st.markdown(" Click below to generate a random digital image")
        if st.button(" Generate Image"):
            arr = np.random.randint(0, 256, (256, 256, 3), dtype=np.uint8)
            img = Image.fromarray(arr)
            st.image(img, caption=" Random Digital Image", use_column_width=True)

    elif task == "Swap Faces in Two Images":
        st.markdown(" Upload 2 face images (front-facing, clear)")
        img1 = st.file_uploader(" Upload Image 1", type=["jpg", "png"])
        img2 = st.file_uploader(" Upload Image 2", type=["jpg", "png"])
        if st.button(" Swap Faces"):
            if img1 and img2:
                file1 = tempfile.NamedTemporaryFile(delete=False).name + ".jpg"
                file2 = tempfile.NamedTemporaryFile(delete=False).name + ".jpg"
                with open(file1, "wb") as f: f.write(img1.read())
                with open(file2, "wb") as f: f.write(img2.read())

                face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
                imgA = cv2.imread(file1); imgB = cv2.imread(file2)
                grayA, grayB = cv2.cvtColor(imgA, cv2.COLOR_BGR2GRAY), cv2.cvtColor(imgB, cv2.COLOR_BGR2GRAY)
                facesA, facesB = face_cascade.detectMultiScale(grayA), face_cascade.detectMultiScale(grayB)

                if len(facesA) and len(facesB):
                    (x1, y1, w1, h1) = facesA[0]
                    (x2, y2, w2, h2) = facesB[0]
                    faceA = cv2.resize(imgA[y1:y1+h1, x1:x1+w1], (w2, h2))
                    faceB = cv2.resize(imgB[y2:y2+h2, x2:x2+w2], (w1, h1))
                    imgA[y1:y1+h1, x1:x1+w1] = faceB
                    imgB[y2:y2+h2, x2:x2+w2] = faceA

                    col1, col2 = st.columns(2)
                    col1.image(imgA, channels="BGR", caption="Image 1 (Face Swapped)")
                    col2.image(imgB, channels="BGR", caption="Image 2 (Face Swapped)")
                else:
                    st.error(" Could not detect faces in one or both images.")
            else:
                st.warning(" Please upload both images first.")




# ---======================Linux Command Center============================= ---
elif section == "💻 Linux Command Center":
    st.markdown("<h2 style='text-align: center; color:#FF9800;'>🐧 Linux Command Center</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; font-size:16px; color:#cccccc;'>Run Linux commands via <b>Remote SSH</b></p>", unsafe_allow_html=True)
    st.markdown("---")

    run_mode = st.radio(" Select Mode:", ["Remote SSH"], horizontal=True)

    # ==================---------- SSH --------===================
    if run_mode == "Remote SSH":
        st.markdown("###  SSH Configuration")

        ssh_ip = st.text_input(" Server IP Address")
        ssh_user = st.text_input(" Username", key="ssh_user_linux")
        ssh_pass = st.text_input(" Password", type="password", key="ssh_pass_linux")

        ssh_cmd = st.text_input(" Enter command to run remotely:")
        run_ssh = st.button(" Run SSH Command", key="ssh_run_btn")

        if run_ssh:
            if ssh_ip and ssh_user and ssh_pass and ssh_cmd.strip():
                try:
                    client = paramiko.SSHClient()
                    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    client.connect(ssh_ip, username=ssh_user, password=ssh_pass)

                    stdin, stdout, stderr = client.exec_command(ssh_cmd)
                    output = stdout.read().decode()
                    error = stderr.read().decode()

                    if output:
                        st.success(" Command executed successfully!")
                        st.code(output, language="bash")
                    if error:
                        st.error(" Error Output:")
                        st.code(error, language="bash")

                    client.close()
                except Exception as e:
                    st.error(f" SSH connection failed: {e}")
            else:
                st.warning(" Please provide all SSH credentials and a command to run.")


# ================== Docker ==========================
elif section == "🐳 Docker":
    st.markdown("<h2 style='text-align:center; color:#2196F3;'> Docker </h2>", unsafe_allow_html=True)
    st.markdown("---")


    sub_tabs = st.tabs([" Docker Tasks"])

    # ======================= DOCKER =========================
    with sub_tabs[0]:
        st.markdown("###  Docker Remote Execution (via SSH)")

        ssh_ip = st.text_input(" RHEL Server IP", key="ssh_ip_docker")
        ssh_user = st.text_input(" Username", key="ssh_user_docker")
        ssh_pass = st.text_input(" Password", type="password", key="ssh_pass_docker")
        docker_ssh_cmd = st.text_input(" Enter Docker command to run:", key="docker_cmd_docker")
        run_ssh_docker = st.button(" Execute Docker Command", key="docker_ssh_run")

        if run_ssh_docker:
            if ssh_ip and ssh_user and ssh_pass and docker_ssh_cmd.strip():
                try:
                    import paramiko
                    client = paramiko.SSHClient()
                    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    client.connect(ssh_ip, username=ssh_user, password=ssh_pass)

                    stdin, stdout, stderr = client.exec_command(docker_ssh_cmd)
                    output, error = stdout.read().decode(), stderr.read().decode()

                    if output:
                        st.success(" Command executed successfully!")
                        st.code(output, language="bash")
                    if error:
                        st.error(" Error Output:")
                        st.code(error, language="bash")

                    client.close()
                except Exception as e:
                    st.error(f" SSH Connection Failed: {e}")
            else:
                st.warning(" Please provide all SSH credentials and a Docker command.")


# =================Git===================
elif section == "🌿 Git":
    st.markdown("<h2 style='text-align: center; color:#b19ff9;'>Git</h2>", unsafe_allow_html=True)
    st.subheader(" Git Toolkit")

    st.markdown("""
    Manage your Git workflow directly from this dashboard.
    """)

    git_task = st.selectbox(" Choose a Git operation:", [
        "Initialize New Git Repo",
        "Add File and Commit",
        "Create New Branch",
        "Merge Branch into Main",
        "View Git Log",
        "Fork + Clone + PR (Instructions)"
    ])

    project_path = st.text_input(" Enter your WSL project directory path:")

    def run_git(cmd):
        """Helper to run git commands in WSL"""
        try:
            result = subprocess.check_output(
                ["wsl", cmd],
                stderr=subprocess.STDOUT,
                shell=True,
                text=True
            )
            st.success(" Command executed successfully")
            st.code(result, language="bash")
        except subprocess.CalledProcessError as e:
            st.error(" Error executing command:")
            st.code(e.output, language="bash")

    # Git Tasks
    if git_task == "Initialize New Git Repo":
        if st.button(" Initialize Git Repo"):
            if project_path.strip():
                run_git(f"cd {project_path} && git init")
            else:
                st.warning(" Please enter a valid project path.")

    elif git_task == "Add File and Commit":
        filename = st.text_input(" Enter filename to create (e.g., README.md):")
        commit_msg = st.text_input(" Enter commit message:")
        if st.button(" Add & Commit File"):
            if project_path.strip() and filename.strip() and commit_msg.strip():
                run_git(f'cd {project_path} && touch {filename} && git add {filename} && git commit -m "{commit_msg}"')
            else:
                st.warning(" Please provide filename and commit message.")

    elif git_task == "Create New Branch":
        branch = st.text_input(" New branch name:")
        if st.button(" Create Branch"):
            if project_path.strip() and branch.strip():
                run_git(f"cd {project_path} && git checkout -b {branch}")
            else:
                st.warning(" Please enter a branch name.")

    elif git_task == "Merge Branch into Main":
        merge_branch = st.text_input("Branch to merge into main:")
        if st.button(" Merge Now"):
            if project_path.strip() and merge_branch.strip():
                run_git(f"cd {project_path} && git checkout main && git merge {merge_branch}")
            else:
                st.warning(" Please enter a branch name to merge.")

    elif git_task == "View Git Log":
        if st.button(" Show Git Log"):
            if project_path.strip():
                run_git(f"cd {project_path} && git log --oneline --graph --decorate")
            else:
                st.warning(" Please enter a valid project path.")

    elif git_task == "Fork + Clone + PR (Instructions)":
        st.markdown("""
        ###  GitHub Fork + Pull Request Workflow

        1. **Fork a repository** via GitHub  
        2. Clone it locally:  
        ```bash
        git clone https://github.com/cheshta1710/git_project
        ```
        3. Create a new branch for your changes:  
        ```bash
        git checkout -b feature-branch
        ```
        4. Make your changes, then commit & push:  
        ```bash
        git add .
        git commit -m "Your changes"
        git push origin feature-branch
        ```
        5. Open a **Pull Request** from GitHub’s web interface 🎉
        """)



# =================== Kubernetes ========================
elif section == "☸️ Kubernetes":
    st.markdown("<h2 style='text-align: center; color:#ffff00;'>Kubernetes</h2>", unsafe_allow_html=True)
    st.subheader(" Kubernetes Command Center ")
    st.markdown("Run your Kubernetes commands securely on a remote RHEL server.")

    with st.expander(" SSH Credentials", expanded=True):
        ssh_ip = st.text_input(" RHEL IP Address", key="k8s_ip")
        ssh_user = st.text_input(" Username", key="ssh_user_k8s")
        ssh_pass = st.text_input(" Password", type="password", key="ssh_pass_k8s")

    k8s_cmd = st.text_input(
        " Enter Kubernetes command",
        value="kubectl get pods -A",
        key="k8s_cmd_input"
    )

    run_ssh_k8s = st.button(" Execute K8s Command", key="k8s_run")

    if run_ssh_k8s:
        if ssh_ip and ssh_user and ssh_pass and k8s_cmd.strip():
            try:
                import paramiko
                with st.spinner("Connecting to remote server..."):
                    client = paramiko.SSHClient()
                    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    client.connect(ssh_ip, username=ssh_user, password=ssh_pass)

                    stdin, stdout, stderr = client.exec_command(k8s_cmd)
                    output = stdout.read().decode()
                    error = stderr.read().decode()
                    client.close()

                if output:
                    st.success(" Command executed successfully!")
                    st.markdown("###  Remote Kubernetes Output:")
                    st.code(output, language="bash")
                if error:
                    st.error(" Error Output:")
                    st.code(error, language="bash")

            except Exception as e:
                st.error(f" SSH Connection Failed: {e}")
        else:
            st.warning(" Please fill in all fields to run the Kubernetes command.")

# ======================= AWS Automation======================
elif section == "☁️ AWS":
    st.markdown("<h2 style='text-align: center; color:#e7d2cc;'>AWS Automation</h2>", unsafe_allow_html=True)
    st.subheader(" AWS Cloud Automation (via Boto3)")
    st.markdown("""

    **Features Available:**  
    -  EC2 Instance Management (Launch/Terminate)  
    -  CloudWatch Log Insights  
    -  S3 File Upload (Presigned URLs)  
    -  Speech-to-Text with AWS Transcribe   

    ---
    """)

    aws_task = st.selectbox(" Select AWS operation to perform:", [
        " Launch EC2 Instance",
        " Terminate EC2 Instance",
        " Read CloudWatch Logs",
        " Upload File to S3 (Presigned URL)",
        " Convert Audio to Text using Transcribe"
    ])

   
    if aws_task == " Launch EC2 Instance":
        st.markdown("###  Launch a New EC2 Instance")
        with st.expander(" About this action"):
            st.info("This will spin up a new EC2 instance using the provided AMI and key pair.")

        region = st.text_input(" Region", "ap-south-1")
        ami = st.text_input(" AMI ID", "") 
        instance_type = st.text_input(" Instance Type", "t2.micro")
        key = st.text_input(" Key Pair Name")

        if st.button("Launch EC2 Instance"):
            try:
                ec2 = boto3.resource("ec2", region_name=region)
                instance = ec2.create_instances(
                    ImageId=ami, InstanceType=instance_type,
                    KeyName=key, MaxCount=1, MinCount=1
                )[0]
                st.success(f" Instance launched successfully! ID: `{instance.id}`")
            except Exception as e:
                st.error(f" {str(e)}")

    
    elif aws_task == " Terminate EC2 Instance":
        st.markdown("### Terminate an EC2 Instance")
        instance_id = st.text_input("Enter EC2 Instance ID:")
        if st.button("Terminate Instance"):
            try:
                ec2 = boto3.resource("ec2")
                inst = ec2.Instance(instance_id)
                inst.terminate()
                st.success(f" Termination initiated for `{instance_id}`")
            except Exception as e:
                st.error(f" {str(e)}")

    
    elif aws_task == " Read CloudWatch Logs":
        st.markdown("###  Read CloudWatch Logs")
        
        group = st.text_input("Enter Log Group Name (e.g., `/aws/lambda/test`)")
        if st.button("Fetch Logs"):
            try:
                logs = boto3.client("logs")
                streams = logs.describe_log_streams(logGroupName=group, limit=1)
                log_stream = streams['logStreams'][0]['logStreamName']
                events = logs.get_log_events(logGroupName=group, logStreamName=log_stream)
                st.markdown("####  Recent Log Events:")
                for e in events['events']:
                    st.code(e['message'], language="bash")
            except Exception as e:
                st.error(f" {str(e)}")

    
    elif aws_task == "Upload File to S3 (Presigned URL)":
        st.markdown("###  Upload File to S3")
        s3 = boto3.client("s3")
        bucket = st.text_input(" S3 Bucket Name")
        object_name = st.text_input(" Object Key (e.g., myfile.txt)")
        file = st.file_uploader(" Choose file to upload")

        if st.button("Generate Presigned URL"):
            try:
                url = s3.generate_presigned_url(
                    "put_object",
                    Params={"Bucket": bucket, "Key": object_name},
                    ExpiresIn=3600
                )
                st.success(" Presigned URL Generated (valid 1hr):")
                st.code(url, language="bash")

                if file:
                    res = requests.put(url, data=file.getvalue())
                    if res.status_code == 200:
                        st.success(" File uploaded successfully to S3!")
                    else:
                        st.error(" Upload failed.")
            except NoCredentialsError:
                st.error(" AWS credentials not found.")
            except Exception as e:
                st.error(f" {str(e)}")

    

    elif aws_task == " Convert Audio to Text using Transcribe":
        st.markdown("###  AWS Transcribe - Audio → Text")
        st.markdown("Upload an audio file (stored in **S3**) and transcribe it to text.")
        job = st.text_input(" Transcription Job Name")
        audio_url = st.text_input(" Public S3 Audio File URL")
        lang = st.selectbox(" Language", ["en-US", "hi-IN", "fr-FR"])

        if st.button("Start Transcription Job"):
            try:
                transcribe = boto3.client("transcribe")
                transcribe.start_transcription_job(
                    TranscriptionJobName=job,
                    Media={"MediaFileUri": audio_url},
                    MediaFormat="mp3",
                    LanguageCode=lang
                )
                st.success(f" Transcription job `{job}` started successfully!")
                st.info(" Use CloudWatch or Boto3 to check job status.")
            except Exception as e:
                st.error(f" {str(e)}")
