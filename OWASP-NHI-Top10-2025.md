---
title: "OWASP Non-Human Identities Top 10 - 2025"
subtitle: "Offline copy of the OWASP NHI Top 10 project documentation"
source: "https://owasp.org/www-project-non-human-identities-top-10/2025/"
repository: "https://github.com/OWASP/www-project-non-human-identities-top-10"
commit: "16f8b79394662c6467eb7a1907b6af7e209b1fd9"
commit_date: "2026-07-02"
license: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)"
---

# Home

Welcome to the **OWASP Non-Human Identity (NHI) Top 10 - 2025**!

This project outlines the **top 10 risks associated with non-human identities (NHIs)** for application developers. With NHIs becoming vital in development pipelines, understanding these risks is critical.

The list was compiled by identifying key risks organizations face with NHIs and ranking them using the [OWASP Risk Rating Methodology](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology). Data sources included real-world breaches, surveys, CVE databases, and more. For details on our process, see [Ranking Criteria](#ranking-criteria) and [Methodology and Data](#methodology-and-data).

Start with the project's [Introduction](#introduction), and explore the [OWASP Non-Human Identity Top 10 - 2025](#owasp-top-10-non-human-identities-risks---2025) for an overview of the risks.

Contributions are welcome! See our [Contributing Guidelines](https://github.com/OWASP/www-project-non-human-identities-top-10/blob/main/CONTRIBUTING.md) to get involved and help improve the project.


# Table of Contents

* [Introduction](#introduction)
* [Ranking Criteria](#ranking-criteria)
* [Methodology and Data](#methodology-and-data)
* [OWASP Top 10 Non-Human Identities Risks - 2025](#owasp-top-10-non-human-identities-risks---2025)
* [NHI1:2025 Improper Offboarding](#nhi12025-improper-offboarding)
* [NHI2:2025 Secret Leakage](#nhi22025-secret-leakage)
* [NHI3:2025 Vulnerable Third-Party NHI](#nhi32025-vulnerable-third-party-nhi)
* [NHI4:2025 Insecure Authentication](#nhi42025-insecure-authentication)
* [NHI5:2025 Overprivileged NHI](#nhi52025-overprivileged-nhi)
* [NHI6:2025 Insecure Cloud Deployment Configurations](#nhi62025-insecure-cloud-deployment-configurations)
* [NHI7:2025 Long-Lived Secrets](#nhi72025-long-lived-secrets)
* [NHI8:2024 Environment Isolation NHI](#nhi82024-environment-isolation-nhi)
* [NHI9:2025 NHI Reuse](#nhi92025-nhi-reuse)
* [NHI10:2025 Human Use of NHI](#nhi102025-human-use-of-nhi)
* [Open-Source Detection Resources](#open-source-detection-resources)
* [Release Notes](#release-notes)


# Introduction

## What Are Non-Human Identities (NHIs)?

Non-human identities (NHIs) are used to identify, authenticate, and authorize different software entities to access secured resources. These entities include applications, workloads, APIs, bots, and automated systems. Unlike human identities, NHIs are not controlled and often not intrinsically tied to a human. Their identity object and authentication often work differently to that of a human, and common human user security measures do not apply to them.

Examples of NHIs include:

- **Service accounts** used in backend systems to connect multiple subsystems.
- **Roles** associated with automated services to access cloud resources.
- **API or Access Keys** used by microservices to access database applications.
- **Applications** used by third parties to perform tasks and enhancements.

NHIs support a variety of different credentials and authentication methods, including passwords, certificates, tokens, keys, and more.

As modern software becomes increasingly automated and interconnected, NHIs have become essential to application development.

---

## The Importance of Securing NHIs

Mismanagement of NHIs introduces significant security risks. Key issues include:

- **Excessive Permissions**: NHIs are commonly granted very broad access to resources which leads to a widespread damage if compromised.
- **Unnecessary Use of Long Term Credentials**: many cloud environments provide facilities for automatic generation of short-term credentials that obviate the need for hard-to-manage long-term secrets. Such facilities include AWS *Roles*, Azure *Managed Identities* and the cloud-agnostic SPIFFE SVIDs.
- **Credential Mismanagement**: NHI credentials can easily be wrongly managed: leaving hardcoded keys in code, poor or no rotation policies, and usage of deprecated authentication method make NHI vulnerable to compromise. 
- **Lack of Monitoring**: NHIs are notoriously under-monitored, allowing malicious activity to go unnoticed.

The key issues above make it so a compromised NHIs can lead to unauthorized access, data breaches, or attacks on infrastructure. With NHIs playing critical roles in development pipelines, cloud environments, and SaaS ecosystems, securing them is essential.

---

## Examples of Risks and Breaches

In recent worlds, with the increase of prevalence in using NHIs, real-world incidents involving a compromised NHI have grown exponentially. Some of the highest profile incidents are presented below and demonstrate the risks of insecure NHIs:

- [**Microsoft's Midnight Blizzard Breach (January 2024)**](https://www.microsoft.com/en-us/security/blog/2024/01/25/midnight-blizzard-guidance-for-responders-on-nation-state-attack/): A nation-state actor, Midnight Blizzard, initiated an attack against Microsoft's tenant. After gaining access to a non-production Microsoft 365 test tenant, they exploited a legacy OAuth application — an unmanaged non-human identity — with full privileges to access Microsoft's production environment. This led to unauthorized access to corporate email accounts, resulting in the exfiltration of sensitive communications and documents. 
- [**Okta's Support System Breach (November 2023)**](https://sec.okta.com/articles/2023/11/unauthorized-access-oktas-support-case-management-system-root-cause): Okta has experienced a security breach involving a compromised service account. An employee had saved the credentials for this service account to their personal Google account after signing in on an Okta-managed device. The compromise of the employee's personal Google account allowed attackers to obtain these credentials, granting unauthorized access to Okta's customer support system. The attackers accessed files related to 134 customers, including HTTP Archive (HAR) files containing sensitive data like session tokens.
- [**Internet Archive's Zendesk Support Platform Breach (October 2024)**](https://www.bleepingcomputer.com/news/security/internet-archive-breached-again-through-stolen-access-tokens/): Attackers exploited unrotated access tokens tied to the Internet Archive's Zendesk support platform, leading to unauthorized access and potential data exposure.  This incident highlights the importance of regularly rotating and securing non-human identity credentials to prevent unauthorized access. 

---

## About the OWASP NHI Top 10 Project

The **OWASP Non-Human Identity (NHI) Top 10** identifies and ranks the most critical risks associated with NHIs, providing a practical guide for developers and organizations. 

### Why This Project Matters

As NHIs become more prevalent, securing them has become as important as protecting human users. This project aims to:

- Raise awareness of NHI-related security challenges.
- Offer actionable insights for securing NHIs from their most dangerous risks.
- Help developers and organizations prioritize risks and implement best practices.

### How We Built the List

We identified key risks through real-world incidents, surveys, CVE databases, and industry input. Using the collected data and based on the [OWASP Risk Rating Methodology](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology), we ranked the top 10 risks to provide a clear prioritized list.

### What Developers Should Do

Developers can use this project to:

1. Understand the risks associated with NHIs in their applications.
2. Apply the recommended practices to secure NHIs and mitigate threats.
3. Monitor and improve their NHI security continuously.


# Ranking Criteria

The OWASP NHI Top-10 2025 project used OWASP's [Risk Rating Methodology](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology) to define and evaluate the risk criteria.

The goal of the project was to identify, prioritize, and rank risks associated with non-human identities (NHIs). To achieve this, we focused exclusively on inherent risk factors, without considering the likelihood of a specific threat scenario occurring or the organization-specific nuances of managing NHIs. 

This methodology ensures a consistent approach that highlights the most pressing risks but remains adaptable to various environments.

## Criteria and Terminology

The table below summarizes the criteria and terminology used in the ranking process:

| **Threat Agents: Exploitability** | **Security Weakness: Prevalence** | **Security Weakness: Detectability** | **Impact: Technical** |
|----------------------------------|------------------------------------|--------------------------------------|-----------------------|
| Easy: **3**                      | Widespread: **3**                  | Hard: **3**                          | Severe: **3**         |
| Average: **2**                   | Common: **2**                      | Average: **2**                        | Moderate: **2**       |
| Hard: **1**                      | Uncommon: **1**                    | Easy: **1**                           | Low: **1**            |

### Explanation of Assumptions

To maintain consistency, specific assumptions were applied during the ranking process:

- **Exploitability:** Scores assume that the organization is already vulnerable to the risk and that the threat actor has sufficient knowledge to attempt exploitation.
- **Impact:** The impact scores reflect a "worst-case scenario," considering the most severe consequences that could arise from the risk.
- **Prevalence:** The prevalence ratings focus on how widespread the security weakness is across environments, without factoring in mitigation efforts.
- **Detectability:** This considers how challenging it would be for an organization to identify the security weakness, assuming usual detection mechanisms are in place.

By grounding the ranking process in these assumptions, we aim to provide a clear and actionable framework for understanding and addressing risks related to non-human identities.


# Methodology and Data

## Overview

During the drafting of risks, examples, and reference collection, data from various sources were gathered to support future criteria ranking.

### Data Sources

The following sources were identified and utilized:

1. **Recent Breaches**: A compilation of [high-profile breaches](https://docs.google.com/document/d/18Bu2ixzbxWFP-OBt7ZeOojBsOQ9daqUc8jw6uETbOO0/edit?tab=t.f6ika6u9gf17#heading=h.m5vxaikeuzj1) from the past 3 years involving Non-Human Identity (NHI) abuse at one or more stages of the attack.

2. **CVE Scores**: Publicly available vulnerabilities from the [NVD](https://nvd.nist.gov) (National Vulnerability Database) were analyzed, using CVSS severity scores as a key metric.

3. **Survey Data**: Surveys highlighting pressing issues in the NHI domain were compiled into data points supporting criteria ranking for each risk. These included:
   - Datadog's State of Cloud Security (2022, [2023](https://www.datadoghq.com/state-of-cloud-security-2023/), and [2024](https://www.datadoghq.com/state-of-cloud-security/))
   - CSA NHI Report ([2024](https://cloudsecurityalliance.org/artifacts/state-of-non-human-identity-security-survey-report))
   - Verizon's Data Breach Investigations Report (DBIR, [2024](https://www.verizon.com/business/resources/reports/2024-dbir-data-breach-investigations-report.pdf))

## Methodology

### Initial Drafting

The project team initially drafted 12 risks within the Non-Human Identity security domain. This process involved consultation with:

- Prominent community figures

- Vulnerability databases

- Publicly available incident reports

Only issues reported within the past three years were considered. Each identified risk was documented with a description, example attacks, and relevant references. The initial draft was shared publicly for review and feedback.

### Data Collection

In the second phase, the team began collecting and reviewing publicly available data. The collected data was matched to specific data points for each risk, ensuring comprehensive coverage.

### Criteria and Ranking Methodology

The team convened to discuss and finalize the ranking methodology. The following criteria were selected as the most relevant metrics:

- **Exploitability**

- **Detectability**

- **Prevalence**

- **Technical Impact**

Terminology was aligned with these criteria (see [Ranking Criteria](#ranking-criteria) for details).

### Risk Ranking

Each contributor was assigned specific risks to evaluate. The team ranked each risk according to the collected data points and aligned them with the chosen terminology. This work resulted in an initial draft of the OWASP NHI Top-10.

### Validation and Finalization

The draft rankings were shared publicly, and the team held review meetings to:

- Validate consistency across risks

- Ensure alignment with terminology

- Confirm that scores were supported by the collected data points

In the final phase, the team assigned weights to each criterion based on its impact on risk severity. Terminology values were converted into numerical scores, and a weighted average was calculated for each risk. This process produced the [final risk scores](https://docs.google.com/spreadsheets/d/1pAOrTpD-3tRzCUqLhfTuMkN_SbhIjC7Icvf6vqqYOOU/edit?gid=0#gid=0).


# OWASP Top 10 Non-Human Identities Risks - 2025

| **Risk** |  **Description** | 
|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| [NHI1:2025 Improper Offboarding](#nhi12025-improper-offboarding) | Improper offboarding refers to the inadequate deactivation or removal of non-human identities (NHIs) such as service accounts and access keys when they are no longer needed. Unmonitored and deprecated services may remain vulnerable, and their associated NHIs can be exploited by attackers to gain unauthorized access to sensitive systems and data. |
| [NHI2:2025 Secret Leakage](#nhi22025-secret-leakage) | Secret Leakage refers to the leakage of sensitive NHIs such as API keys, tokens, encryption keys, and certificates to unsanctioned data stores throughout the software development lifecycle. <br/> When secrets are leaked — for instance, hard-coded into source code, stored in plain text configuration files, or sent over public chat applications — they become susceptible to exposure. |
| [NHI3:2025 Vulnerable Third-Party NHI](#nhi32025-vulnerable-third-party-nhi) | Third-party non-human identities (NHIs) are extensively integrated into the development workflow, both through the use of integrated development environments (IDEs) and their extensions and also through the use of 3rd party SaaS. <br/> If a third-party extension is compromised—whether through a security vulnerability or a malicious update—it can be exploited to steal these credentials or misuse the granted permissions. |
| [NHI4:2025 Insecure Authentication](#nhi42025-insecure-authentication) | Developers frequently integrate internal and external (third-party) services into their applications. These services require access to resources within these systems, necessitating authentication credentials. <br/> However, some authentication methods are deprecated, vulnerable to known attacks, or considered weak due to outdated security practices. Utilizing insecure or obsolete authentication mechanisms can expose organizations to significant risks. |
| [NHI5:2025 Overprivileged NHI](#nhi52025-overprivileged-nhi) | During application development and maintenance, developers or administrators may assign NHIs with significantly more privileges than required for their function. When an over-privileged NHI is compromised — whether through vulnerabilities in the application, malware, or other security breaches — attackers can exploit the excessive permissions. |
| [NHI6:2025 Insecure Cloud Deployment Configurations](#nhi62025-insecure-cloud-deployment-configurations) | Continuous Integration and Continuous Deployment (CI/CD) applications enable developers to automate the process of building, testing, and deploying code to production environments. <br/> These integrations often require authentication with cloud services, typically achieved using static credentials or OpenID Connect (OIDC). <br/> Static credentials can be inadvertently exposed through code repositories, logs, or configuration files. If compromised, these credentials can provide attackers with persistent and potentially privileged access to production environments. <br /> While OIDC offers a more secure alternative, if the identity tokens are not properly validated or there are no strict conditions on token claims unauthorized users might exploit these weaknesses to gain access. |
| [NHI7:2025 Long-Lived Secrets](#nhi72025-long-lived-secrets) | Long-lived Secrets refers to the use of sensitive NHIs such as API keys, tokens, encryption keys, and certificates with expiration dates that are too far in the future or that don’t expire at all. <br/> If a breached secret is long-lived, it provides attackers with access to sensitive services without any time constraints. |
| [NHI8:2025 Environment Isolation](#nhi82024-environment-isolation-nhi) | Environment isolation is a fundamental security practice in cloud application deployment, where separate environments are used for development, testing, staging, and production. <br/> NHIs are often utilized during the deployment process and throughout an application's lifecycle. However, reusing the same NHIs across multiple environments—especially between testing and production—can introduce significant security vulnerabilities. |
| [NHI9:2025 NHI Reuse](#nhi92025-nhi-reuse) | Reusing the same NHI across different applications, services, or components — even if they are deployed together — introduces significant security risks. If an NHI is compromised in one area, an attacker can exploit it to gain unauthorized access to other parts of the system that use the same credentials. |
| [NHI10:2025 Human Use of NHI](#nhi102025-human-use-of-nhi) | During application development and maintenance, developers or administrators may misuse NHIs for manual tasks that should be performed using individual human identities with appropriate privileges. This practice introduces significant security risks such as elevated privileges for NHIs, lack of auditing and accountability due to indistinguishable activity between humans and automation. |


# NHI1:2025 Improper Offboarding

| Threat Agents & Attack Vectors                    | Security Weakness                                                                                          | Impact                                         |
|---------------------------------------------------|-------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| Exploitability: **Easy**            | Prevalence: **Widespread**<br>Detectability: **Hard**                       | Technical: **Severe**<br>Business: **Specific**     |
| Exploiting an improperly offboarded NHI greatly depends on context. Considering the case of an inside threat or lateral movement, it’s quite simple to identify what necessary credentials are needed to exploit the improperly offboarded identity. | The current offboarding capabilities for NHIs (such as service accounts) are inadequate, and organizations seldom utilize available options. As a result, many NHIs remain active long after they are no longer needed or after the original owner departs.<br>Security teams lack effective tools to identify NHIs that are no longer used and were not properly offboarded. Current detection methods rely on incomplete information that takes a long time to compile and analyze.      | Because insiders often have deep knowledge of an organization, exploiting improperly offboarded NHIs could lead to compromise of critical systems, exfiltration of sensitive data and usage of advanced persistence methods. |

## Description
Improper offboarding refers to the inadequate deactivation or removal of non-human identities (NHIs) such as service accounts and access keys when they are no longer needed. This situation typically arises due to one of the following scenarios:
1. When applications are deprecated or services are taken offline, rendering the NHIs they depended on unneeded and unused (commonly referred to as "stale" or "dormant").
2. When the original owner departs, but the associated NHIs remain active without a new designated owner (commonly referred to as "orphaned").
3. When an administrator or developer, who is often _not_ the actual owner of the NHIs, is exposed to their credentials and then leaves the organization without revoking them (commonly referred to as "partially offboarded employee").

The failure to properly offboard NHIs poses significant security risks. Unmonitored and deprecated services may remain vulnerable, and their associated NHIs can be exploited by attackers to gain unauthorized access to sensitive systems and data. Additionally, such NHIs may retain elevated permissions, amplifying the potential damage from any security breach.

## Example Attack Scenarios
- **Dormant Kubernetes Service Accounts:** A Kubernetes cluster belonging to a decommissioned service retains active service accounts. If an attacker gains access to this unmonitored cluster, they could exploit these service accounts to interact with other resources within the organization's infrastructure, potentially leading to data exfiltration or further compromise.
- **Ex-Employee Exploiting Unrevoked Credentials:** An employee managing automated services, with access to certain credentials, leaves the organization. The associated NHIs remain active and the credentials are not revoked or rotated, allowing the ex-employee to misuse still-valid credentials and remotely access organizational systems. This can be done even if the employee's personal account was revoked, resulting in unauthorized data access, service disruptions, or sabotage.
- **Leftover Apps Used for Privilege Escalation & Lateral Movement:** An application created in a non-production environment for workload testing is connected to a sensitive environment as part of a testing suite. Even after the workload is moved to production, the application is not decommissioned. Consequently, an attacker compromising the less secure non-production environment could use this application to move laterally within the organization.
- **Employee leaves, but the account remains:** A skilled application developer who built a business-critical application departs from the organization. Although ownership is transferred to a new team, no one fully understands the application’s operations, especially that it relies on an access key. Over time, this key remains active and unnoticed, creating a security vulnerability and a prime target for stealthy lateral movement.

## How to Prevent
- Implement an offboarding process that reviews all NHIs associated with departing employees. Determine if the associated NHIs are still required - if not, decommission them; otherwise, transfer ownership to another employee and rotate any credentials that the departing employee had access to.
- Automate offboarding steps wherever possible by integrating HR systems with identity and access management (IAM) tools.
- Periodically recertify NHIs to confirm they are still in use, actively needed, and have valid owners. Decommission any identities found to no longer be needed, and ensure all NHIs have assigned owners.
- Regularly audit active NHIs to monitor ongoing usage and block potential misuse.

## References
- [Oasis Security: Decommissioning Orphaned and Stale Non-Human Identities](https://www.oasis.security/resources/blog/decommissioning-orphaned-and-stale-non-human-identities)
- [Ex-Employee Accessed Former Company's System and Deleted Resources](https://www.channelnewsasia.com/singapore/former-employee-hack-ncs-delete-virtual-servers-quality-testing-4402141)
- [Microsoft Breach by Midnight Blizzard Threat Actor](https://msrc.microsoft.com/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard/)

## Data Points
- CSA NHI Report - 31% answers put insufficient NHI offboarding as one of the top 3 most concerning NHI threats. (5/10)
- CSA NHI Report - 32% of times orphaned identities were the cause for NHI-related security incidents. (4/10)
- CSA NHI Report - 15% of organizations need automated provisioning and de-provisioning as the most important capability of an NHI tool. (9/16)
- CSA NHI Report - 51% of organizations have no formal process to offboard or revoke long lived API keys.
- Recent Breach - [Microsoft Breach](https://medium.com/@ronilichtman/how-to-protect-yourself-from-the-microsoft-oauth-attack-powershell-scripts-included-71b398034b8d)


# NHI2:2025 Secret Leakage

| Threat agents/Attack vectors                                                                                                                                                                     | Security Weakness                                                                                                             | Impacts                                                                                                                                                             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Exploitability: **Easy**                                                                                                                                                                        | Prevalence: **Common**<br>Detectability:  **Hard**                                                                        | Technical: **Severe**<br>Business: **Specific**                                                                                                                    |
| Successfully exploiting a Leaked Secret is extremely easy given the fact that the secret enables the attacker to authenticate as the legitimate application. | Secrets are a common authentication method for machine-to-machine communication including API Keys, Access Keys, DB credentials. Throughout the development lifecycle, secrets are used to build new features and test machine-to-machine integrations and therefore tend to proliferate in the organization to many different data stores.<br />Detecting Leaked Secrets is difficult given the sheer variety of data stores in which they may appear. For example, Secrets can leak to developer endpoints, application logs, configuration files, SaaS providers, Cloud platforms and more. | Secrets tend to hold credentials for high-impact NHI (such as API Keys and Database connection strings), therefore impact on breach is Severe. |


## Description

Secret Leakage refers to the leakage of sensitive NHIs such as API keys, tokens, encryption keys, and certificates to unsanctioned data stores throughout the software development lifecycle. Developers frequently use these secrets to enable applications to authenticate and interact with various services and resources within an organization. However, when secrets are leaked —for instance, hard-coded into source code, stored in plain text configuration files, or sent over public chat applications —they become susceptible to exposure.
Exposed secrets can lead to significant security risks. If a secret is leaked, whether through code repositories, logs, or malware on a developer's machine, threat actors can exploit it to gain unauthorized access to systems, steal data, or escalate privileges within the network. This can result in data breaches, service disruptions, and a loss of trust from customers and stakeholders.

## Example Attack Scenarios

* **Azure SAS Token Leakage:** An Azure SAS Token is committed to a public Github repository. Attackers use that SAS Token to authenticate to the associated Azure subscription and leak internal Microsoft Teams messages.
* **Delinea Admin API Key:** A Delinea Admin API Key is stored in a script in an employee-public file share. An attacker with limited privileges in the corporate network identifies the API Key, reads an admin credential from the PAM and escalates their privilege in the corporate network.



## How To Prevent

* **Use Ephemeral Credentials Where Possible**
   - Replace static secrets with short-lived, ephemeral credentials that are generated on-demand (e.g., AWS STS, Azure Managed Identities, or OAuth tokens).
   - Ephemeral credentials reduce the risk of long-term exposure.

* **Use Secret Management Tools**
   - Store secrets securely using dedicated secret management tools such as AWS Secrets Manager, Azure Key Vault, or HashiCorp Vault.
   - Ensure secrets are not hardcoded in source code, configuration files, or scripts.

* **Automate Secret Detection**
   - Integrate secret scanning tools (e.g., GitHub Secret Scanning, TruffleHog, Gitleaks, Kingfisher) into CI/CD pipelines to detect and prevent secrets from being committed to repositories.

* **Restrict Secret Scope and Permissions**
   - Follow the principle of least privilege by restricting access to secrets to only the applications and services that require them.
   - Use role-based access control (RBAC) to enforce fine-grained permissions.

* **Rotate Secrets Regularly**
   - Automate the process of secret rotation to reduce the impact of exposed credentials.
   - Use tools that support secret versioning and automated updates in dependent services.

## Related OWASP Resources
* [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
* [OWASP WrongSecrets project](https://github.com/OWASP/wrongsecrets/)

## References
* 38TB of data accidentally exposed by Microsoft AI researchers - [link](https://www.wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers)
* What Caused the Uber Data Breach? - [link](https://www.upguard.com/blog/what-caused-the-uber-data-breach)
* Microsoft Azure Key Vault: Secrets Management Best Practices - [link](https://learn.microsoft.com/en-us/azure/key-vault/secrets/secrets-best-practices)
* HashiCorp Vault: What is Vault? - [link](https://developer.hashicorp.com/vault/docs/what-is-vault)
* GitHub: Best Practices for Securing Your Code -[link](https://docs.github.com/en/code-security)
* AWS Secrets Manager - [link](https://aws.amazon.com/secrets-manager/)

## Data points
* [CSA NHI Report](https://cloudsecurityalliance.org/artifacts/state-of-non-human-identity-security-survey-report)
    * 31% of times poor secrets management was the cause for NHI-related security incidents. (6/10)
    * 21% of organizations put service accounts as most challenging to manage. (6/16)
    * 26% of organizations need management of secrets lifecycle as the most important capability of an NHI tool. (1/16)
    * 37% of organizations report secrets are stored in environment variables or hard-coded into application code.
* Verizon DBIR
    * 21% of breaches initial action was use of stolen creds (1/10)
* Recent Breaches
    * MSFT SAS Token Breach - [link](https://www.wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers)
    * Uber Breach - [link](https://www.upguard.com/blog/what-caused-the-uber-data-breach)
    * Internet Archive breach - [link](https://www.bleepingcomputer.com/news/security/internet-archive-hacked-data-breach-impacts-31-million-users/)


# NHI3:2025 Vulnerable Third-Party NHI

| Threat agents/Attack vectors                                                                                                                                                                     | Security Weakness                                                                                                             | Impacts                                                                                                                                                             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Exploitability: **Average**                                                                                                                                                                        | Prevalence : **Common**<br>Detectability: **Hard**                                                                        | Technical: **Severe**<br>Business: **Specific**                                                                                                                    |
| Finding a vulnerable 3rd-party application is not trivial and requires some work to achieve. However, once breached, access to the 3rd-party customers/users/clients is simple. | 3rd-party applications are commonly used by developers, such as VSCode extensions and business applications. In many cases, the owners of said extensions are small community or individual developers not following best practices and thus open to vulnerabilities. The 3rd-party implementation is usually hidden from the organization. Furthermore, breaches are uncommonly publicly known, and if so, details are incomplete, making them difficult to monitor. Detecting a breached 3rd-party without advanced notice is near impossible. | Third-party applications are usually given wide access to sensitive material, such as source code, secrets, files, etc. Compromising a developer’s ecosystem can lead to a supply chain attack, the theft of personal data, and the effect on critical systems. |


## Description

Third-party non-human identities (NHIs) are extensively integrated into the development workflow, both through the use of integrated development environments (IDEs) and their extensions and also through the use of 3rd party SaaS. Visual Studio Code (VSCode), for example, has a vast marketplace of extensions that enhance functionality. These extensions often require significant access to the developer's machine, including the ability to read code, access environment variables, and interact with other system resources.
To perform their functions, 3rd parties may need to integrate with external services such as version control systems, databases, virtual machines, and cloud environments. This integration necessitates providing the 3rd parties with sensitive NHIs like access tokens, API keys, or SSH keys. If a third-party extension is compromised—whether through a security vulnerability or a malicious update—it can be exploited to steal these credentials or misuse the granted permissions.
Moreover, 3rd parties can be exposed to hard-coded credentials within the codebase or environment variables that contain sensitive information. If a 3rd party has access to these elements, and it becomes malicious or is already malicious, it can exfiltrate this information. Therefore, relying on third-party NHIs without proper vetting and security measures introduces significant risks to the organization.

## Example Attack Scenarios

* **IDE Integration with Code Repositories** Developers often configure their IDEs to interact directly with code repositories like GitHub or GitLab. This setup requires supplying the IDE or its extensions with personal access tokens (PATs) or SSH keys to enable features like code syncing, pushing commits, and managing pull requests. If an extension is compromised, these credentials can be exposed, allowing unauthorized access to the developer's repositories and potentially sensitive organizational code.
* **Extensions Accessing Cloud Resources** Extensions that facilitate deployment and testing on virtual machines or cloud services require access to cloud environments. Developers provide these extensions with NHIs such as API keys or access tokens to interact with services like AWS, Azure, or Google Cloud Platform. A malicious extension could use these credentials to access, modify, or delete cloud resources, leading to data breaches or service disruptions.
* **3rd Party Service Provider** Developers integrate a 3rd party service provider such as Sisense to create a BI application. The developers create a privileged NHI such as database credentials and send them to the provider as part of the integration process. If the provider is breached, the attacker can leverage the NHI to gain access to the developer’s environment.
* **Compromise via Salesloft Drift OAuth Tokens** GTIG (Google Threat Intelligence Group) observed a threat actor (UNC6395) exploiting compromised OAuth access tokens tied to the Salesloft Drift application. Between Aug 8-18 2025, these tokens were used to exfiltrate large volumes of Salesforce data. Once inside, the actor serached within the stolen data for sensitive credential - including AWS keys, Snowflake tokens and user credentials - and deleted query jobs to hamper detection. Addtional investigation confirmed that the breach reached beyond just Salesforce. OAuth tokens for other Drift integrations (such as "Drift Email") were also compromised. 



## How To Prevent

* **Vet and Limit Third-Party Integrations**  
   - Perform security reviews before integrating third-party tools or services, ensuring vendors follow security best practices.  
   - Grant only the minimum permissions required (principle of least privilege) and regularly audit or revoke unused access.

* **Monitor and Detect Third-Party Behavior**  
   - Continuously monitor third-party activity using logs, API call tracking, and behavior analytics to detect anomalies.  
   - Implement security scanning tools to identify vulnerabilities or malicious behavior in third-party software.

* **Use Ephemeral and Rotating Credentials**  
   - Replace long-term secrets with short-lived, ephemeral credentials (e.g., AWS STS, Azure Managed Identities).  
   - Automate credential rotation to limit the impact of compromised third-party integrations.

* **Prevent SaaS Token Exposure in Integrations**
   - Treat every token as an identity: enforce **least privilege scopes** on OAuth tokens , limiting access per-application and per-integration
   - Use **short-lived or refreshable tokens** and apply automatic rotation to reduce threat vector exposure
   - Monitor and inventory all integrations with third-party apps; periodically review all OAuth tokens and revoke unused or suspicious ones.
   - Enable **anomaly detection and behavior based alerting** for unusual OAuth token usage (e.g., access from unexpected endpoints, unusual API queries)
   - Implement a **crisis response playbook** in case of a suspected breach, have a revocation and reissue process for all connected OAuth tokens and a review process for systems that use them.  


## References
* [JetBrains Security Issue Affecting GitHub Plugin](https://blog.jetbrains.com/security/2024/06/updates-for-security-issue-affecting-intellij-based-ides-2023-1-and-github-plugin/)
* [Malicious VSCode Extensions Stealing Data](https://blog.checkpoint.com/securing-the-cloud/malicious-vscode-extensions-with-more-than-45k-downloads-steal-pii-and-enable-backdoors/)
* [Deep Dive into VSCode Extension Vulnerabilities](https://snyk.io/blog/visual-studio-code-extension-security-vulnerabilities-deep-dive/)
* [Making sense out of the Sisense hack](https://medium.com/@ronilichtman/making-sense-out-of-the-sisense-hack-f61a3d9b80a7)
* [Salesloft Drift Integration Used To Compromise Salesforce Instances](https://unit42.paloaltonetworks.com/threat-brief-compromised-salesforce-instances/)
* [Widespread Data Theft Targets Salesforce Instances via Salesloft Drift](https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift)

## Data points
* [Datadog State of the Cloud 2024]((https://www.datadoghq.com/state-of-cloud-security/))
    * 10% third party integration to AWS are overprivileged.
    * 2% third party integration to AWS are vulnerable to confused deputy vulnerability.
    * Initial access to 365 is made through malicious 3d-party OAuth apps.
* [CSA NHI Report](https://cloudsecurityalliance.org/artifacts/state-of-non-human-identity-security-survey-report)
    * 38% answers put supply chain attacks as one of the top 3 most concerning NHI threats. (2/10)
    * 16% answers put malicious suppliers as one of the top 3 most concerning NHI threats. (9/10)
    * 29% of times compromised external integrations were the cause for NHI-related security incidents. (7/10)
    * 21% of organizations put managing requests for third-party tools and services as most challenging to manage. (10/16)
    * 26% of organizations need visibility into third-party vendors as the most important capability of an NHI tool. (1/16)
    * 38% of organizations reported limited to no visibility into third-party vendors.
* Recent Breaches
    * Sisense Breach - [link](https://medium.com/@ronilichtman/making-sense-out-of-the-sisense-hack-f61a3d9b80a7)


# NHI4:2025 Insecure Authentication

| Threat Agents & Attack Vectors                    | Security Weakness                                                                                          | Impact                                         |
|---------------------------------------------------|-------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| Exploitability: **Easy**            | Prevalence: **Widespread**<br>Detectability: **Easy**                       | Technical: **Moderate**<br>Business: **Specific**     |
| Once an attacker detects an NHI using insecure authentication, they can utilize known techniques and tools to abuse and compromise the NHI. | Legacy applications are present in almost every authorization and usually use the legacy/insecure authentication methods like the implicit OAuth flow, or a service account without MFA.<br>Depending on the type of insecure authentication, detectability can vary between available simple discovery capabilities, to specific insecure authentication offenders that are difficult to identify.      | Insecure protocols are commonly used to facilitate sensitive processes that are given high access. Successful exploitation of an NHI using insecure authentication can lead to account takeover or privilege escalation. 

## Description
Developers frequently integrate internal and external (third-party) services into their SaaS applications and cloud environments to enhance their experience or facilitate operation. These services require access to resources within these systems, necessitating authentication credentials. Multiple authentication methods are available across various platforms, and developers must judiciously select the most secure and appropriate option for their specific use case.
However, some authentication methods are deprecated, vulnerable to known attacks, or considered weak due to outdated security practices. Utilizing insecure or obsolete authentication mechanisms can expose organizations to significant risks, including unauthorized access, data breaches, and compliance violations. It is imperative for developers and organizations to evaluate all available authentication options, adhere to industry best practices, and choose methods that provide robust security features and adherence to standardized protocols like OAuth 2.1 and OpenID Connect (OIDC).


## Example Attack Scenarios
- **Deprecated OAuth Flows:** Certain flows from earlier OAuth versions (OAuth 1.0 and OAuth 2.0) have been deprecated due to security vulnerabilities. For example:
    - **Implicit Flow:** Commonly used for single-page applications, it is now discouraged because it exposes access tokens in the URL, making them susceptible to interception and replay attacks.
    - **Authorization Code Flow without PKCE:** Vulnerable to interception and Cross-Site Request Forgery (CSRF) attacks. Modern implementations should use the Proof Key for Code Exchange (PKCE) extension to enhance security.
- **Non-Standard OAuth Implementations:** Some platforms deviate from official OAuth standards by implementing custom behaviors, such as converting access tokens into cookies or generating JSON Web Tokens (JWTs) on demand. These non-standard practices can introduce unanticipated vulnerabilities, as they may lack the security considerations outlined in the official specifications, potentially leading to security breaches.
- **Use of Credential-Based Authentication over Credential-less Methods:** Cloud providers offer credential-less authentication mechanisms, such as intra-cloud access using instance profiles or OIDC federation. Relying on static, credential-based authentication (like long-lived API keys or passwords) is discouraged because these credentials can be exposed in breaches, code repositories, or logs. Credential-less methods provide temporary, scoped credentials that reduce the risk of credential leakage and misuse.
- **App Passwords Bypassing MFA:** Platforms like Microsoft and Google provide app-specific passwords to support older applications that do not support modern authentication protocols. These passwords bypass MFA, meaning that even if a user has MFA enabled, the app password can be used to access the account without additional verification. Attackers who obtain an app password can exploit this to gain unauthorized access, effectively nullifying the security benefits of MFA and converting the user account into an insecure service account.
- **Legacy Authentication Protocols Using Username and Password:** Some applications continue to use outdated or proprietary authentication flows that rely on direct transmission of usernames and passwords, mimicking<br> OAuth-like behavior without adhering to its security standards. These methods lack the protections offered by official OAuth flows, making them susceptible to credential interception, replay attacks, and man-in-the-middle exploits.


## How to Prevent
- **Adopt Modern Authentication Standards:** Use OAuth 2.1 and OIDC for secure authentication and avoid deprecated flows like Implicit Flow or Authorization Code Flow without PKCE.
- **Leverage Ephemeral Credentials:** Replace static credentials with temporary, scoped tokens through instance profiles or OIDC federation. Use cloud-specific credentials such as those provisioned by Amazon IMDS, or credentials obtained through cloud-agnostic facilities such as SPIFFE.
- **Standardize OAuth Implementations:** Avoid custom practices that deviate from OAuth standards to minimize security gaps.
- **Conduct Regular Security Audits:** Periodically review authentication methods to identify and eliminate deprecated or insecure configurations.

## Related OWASP Resources
* [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

## References
- [Salesforce: Disabling Insecure Authorization Flows](https://help.salesforce.com/s/articleView?id=sf.remoteaccess_disable_username_password_flow.htm&type=5)
- [OAuth 2.0 Security Best Current Practice - Implicit Grant](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics#name-implicit-grant)
- [Salesforce: Username-Password OAuth Flow](https://help.salesforce.com/s/articleView?id=sf.remoteaccess_oauth_username_password_flow.htm&language=en_US&type=5)
- [Auth0: Implicit Flow with Form Post](https://auth0.com/docs/get-started/authentication-and-authorization-flow/implicit-flow-with-form-post)
- [Microsoft Support: Using App Passwords with Apps that Don't Support Two-Step Verification](https://support.microsoft.com/en-us/account-billing/using-app-passwords-with-apps-that-don-t-support-two-step-verification-5896ed9b-4263-e681-128a-a6f2979a7944)
- [Google Account Help: Sign in Using App Passwords](https://support.google.com/accounts/answer/185833?hl=en)

## Data Points
- CSA NHI Report - 22% answers put deprecated access methods as one of the top 3 most concerning NHI threats. (8/10)
- Recent Breach - [MSFT SAS Token Breach](https://www.wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers)
- Recent Breach - [Uber Breach](https://www.upguard.com/blog/what-caused-the-uber-data-breach)
- Recent Breach - [CircleCI Breach](https://circleci.com/blog/jan-4-2023-incident-report/)
- Recent Breach - [Cloudflare Breach](https://medium.com/@ronilichtman/how-cloudflare-got-hoktad-part-one-d5bb75dac3f0)
- Recent Breach - [Snowflake Breach](https://medium.com/@ronilichtman/snowstorm-surrounding-the-recent-snowflake-hack-ab7e51e0c5be)
- Recent Breach - [.env file Breach](https://medium.com/@ronilichtman/large-scale-extortion-via-secrets-in-env-files-why-secret-vaults-just-arent-enough-9b4c568724ca)


# NHI5:2025 Overprivileged NHI

| Threat agents/Attack vectors                                                                                                                                                                     | Security Weakness                                                                                                                                                                                                                                                                                                                                                                                      | Impacts                                                                                                                                                             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Exploitability: **Hard**                                                                                                                                                                        | Prevalence: **Widespread**<br>Detectability: **Average**                                                                                                                                                                                                                                                                                                                                              | Technical: **Severe**<br>Business: **Specific**                                                                                                                    |
| Successfully exploiting an overprivileged NHI requires the threat agent to first gain access to the environment. Therefore, Overprivileged NHI is dependent on a separate initial access vector. | NHIs are very commonly over-privileged because right-sizing privileges for NHIs is a very difficult and time-consuming task. Detection of overprivileged non-human identities varies depending on the type of environment. While cloud environments offer tools that simplify detection, on-premises environments lack similar built-in capabilities, making detection of such identities much harder. | Overprivileged NHI impact is high due to the high amount of privileges associated. These tend to be admin accounts with widespread impact.|


## Description

Non-human identities (NHIs)—such as service accounts, API tokens, and workload identities—are designed for programmatic access to cloud resources and services. They enable applications, services, and automated processes to function securely without human intervention. However, during application development and maintenance, developers or administrators may inadvertently assign NHIs excessive privileges beyond their functional requirements, unnecessarily expanding the potential blast radius in case of a compromise.
When an over-privileged NHI is compromised—whether through vulnerabilities in the application, malware, or other security breaches—attackers can exploit the excessive permissions to:

* **Access Sensitive Data:** Unauthorized access to confidential files, databases, or user information.
* **Escalate Privileges:** Gain higher levels of access within the system, potentially reaching administrative or root levels.
* **Move Laterally Within the Network:** Access other systems or services within the organization's network that the NHI can reach.
* **Install Malicious Software:** Deploy malware, ransomware, or other malicious tools to further compromise the system.
* **Entire cloud account takeover:** Leak of identities related to cloud root account or administrator, could leak to full control and to account takeover.

## Example Attack Scenarios

* **Overprivileged Web Server User:** A web server runs under a local user account on a Linux machine that also has access to other applications, system files, or sensitive data directories. If the web server has a vulnerability that allows remote code execution, an attacker could exploit this to gain control over the web server process. With the excessive permissions of the user account, the attacker could access or modify other applications, steal sensitive data, or make unauthorized system changes.
* **Overprivileged VM:** A Jenkins EC2 instance is mistakenly assigned the AWS AdministratorAccess managed policy, even though it only requires permissions for EKS and ECS. Exploiting a vulnerability on the instance, an attacker gains initial access, leverages the excessive privileges to navigate the cloud environment, and exfiltrates sensitive data from S3 buckets.
* **Overprivileged OAuth Application:** A developer installs the OAuth application that they are developing on a production Azure account and provides it with the AppRoleAssignment.ReadWriteAll privilege despite the App only requiring read access to a specific directory in Azure Blob Storage. This significantly increases the impact of the damage that a malicious entity can inflict if it gets a hold of that application.
* **Database Service Account with Excessive Permissions:** A managed database service operates with a service account that has administrative privileges on the account. If an attacker manages to get access to the database, they could use the service account's high-level permissions to access and perform actions on the entire cloud account.
* **Unrestricted Application User with Broad Network Access:** A database application operates with a service account that has administrative privileges on the server. If an attacker exploits a vulnerability in the database software, they could use the service account's high-level permissions to execute arbitrary commands, install malware, or create new user accounts, leading to full system compromise.


## How To Prevent

* **Enforce the principle of least privilege:** Assign each identity only the permissions essential for its specific tasks, avoiding any form of administrative privileges unless absolutely necessary.
* **Regularly audit and review permissions:** Continuously assess the permissions granted to identities to ensure they are strictly necessary. Audit privileged identities to detect and address potential misuse or overprovisioning.
* **Establish preventive guardrails:** Implement deny policies at the organizational level to prohibit excessively permissive configurations and enforce strict access controls.
* **Leverage Just-in-Time (JIT) access:** Utilize tools that enable temporary, on-demand elevation of privileges, allowing for high-level access only when required and within a defined time frame.

## References
* .env File Breach (August 2024) - [link1](https://unit42.paloaltonetworks.com/large-scale-cloud-extortion-operation/), [link2](https://medium.com/@ronilichtman/large-scale-extortion-via-secrets-in-env-files-why-secret-vaults-just-arent-enough-9b4c568724ca)
* Microsoft Midnight Blizzard breach (January 2024) - [link1](https://msrc.microsoft.com/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard/), [link2](https://medium.com/@ronilichtman/how-to-protect-yourself-from-the-microsoft-oauth-attack-powershell-scripts-included-71b398034b8d)
* Microsoft SAS Token Breach (September 2023) - [link](https://www.wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers)
* CircleCI Breach (January 2023) - [link](https://circleci.com/blog/jan-4-2023-incident-report/)
* Uber Breach (September 2022) - [link](https://www.upguard.com/blog/what-caused-the-uber-data-breach)
* Verkada Breach (March 2021) - [link](https://www.verkada.com/security-update/report/)

## Data points
* [Datadog State of the Cloud 2024](https://www.datadoghq.com/state-of-cloud-security/)
    * 17.6% have excessive data access, such as listing and accessing data from all S3 buckets in the account
    * 10% of clusters have a dangerous node role that has full administrator access, allows for privilege escalation, has overly permissive data access (e.g., all S3 buckets), or allows for lateral movement across all workloads in the account
    * Over one in three Google Cloud VMs (33%) have sensitive permissions to a project
* [CSA NHI Report](https://cloudsecurityalliance.org/artifacts/state-of-non-human-identity-security-survey-report) 
    * 33% answers put over-privileged accounts as one of the top 3 most concerning NHI threats (3/10)
    * 37% of times over-privileged identities were the cause for NHI-related security incidents (2/10)
    * 22% of organizations need managing permissions as the most important capability of an NHI tool (5/16)
    * 26% of organizations believe that over 50% of their service accounts are over-privileged
* [Orca Security State of the Cloud Security report 2022](https://orca.security/wp-content/uploads/2022/09/2022-State-of-Public-Cloud-Security-Report.pdf)
    * 44% of environments have at least one privileged identity access management (IAM) role.
    * 23% have at least one EC2 Instance with Administrator IAM role.


# NHI6:2025 Insecure Cloud Deployment Configurations

| Threat Agents & Attack Vectors                    | Security Weakness                                                                                          | Impact                                         |
|---------------------------------------------------|-------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| Exploitability: **Average**            | Prevalence: **Common**<br>Detectability: **Easy**                       | Technical: **Severe**<br>Business: **Specific**     |
| Generally, discovering misconfigured pipelines is difficult because they are set up within the organization's confines. However, once a threat actor gains simple read access, they can relatively easily reconnoiter the environment and discover vulnerable configurations. | Risks in managing CI/CD pipelines have gained awareness, and as a result, many CI/CD providers support OIDC-based access and push their users to use it. However, many organizations still need to catch up and use hard-coded credentials or insecure OIDC-based authentication. <br> The CI/CD misconfigurations happen on the organizations' “home turf” and thus are easy to search for. Furthermore, current known misconfigurations are well documented. | Successfully compromising a CI/CD misconfiguration could lead to supply chain attacks or rogue access to environments, as most pipelines are granted high-privilege access.

## Description

Continuous Integration and Continuous Deployment (CI/CD) applications enable developers to automate the process of building, testing, and deploying code to production environments. These integrations often require the CI/CD pipelines to authenticate with cloud services, which is typically achieved using either dedicated service accounts with static credentials or OpenID Connect (OIDC) for federated identity management.

Using dedicated service accounts with static credentials in CI/CD pipelines is considered insecure. Static credentials can be inadvertently exposed through code repositories, logs, or configuration files. If compromised, these credentials can provide attackers with persistent and potentially privileged access to production environments, bypassing multi-factor authentication (MFA) and other security measures.

OIDC offers a more secure alternative by allowing CI/CD pipelines to obtain short-lived, dynamically generated tokens for authentication. However, misconfigurations in OIDC setups can introduce vulnerabilities. If the identity tokens are not properly validated or there are no strict conditions on token claims—such as the `sub` (subject) claim—unauthorized users might exploit these weaknesses to gain access to cloud resources.

Proper configuration and management of CI/CD integrations are crucial to maintain the security of the production environment. This includes enforcing the principle of least privilege, implementing robust credential management practices, and ensuring that OIDC tokens are properly validated and restricted to authorized entities.


## Example Attack Scenarios

* **AWS IAM Roles with Misconfigured OIDC Trust Relationships**: AWS roles that allow OIDC access through `AssumeRoleWithWebIdentity` can be misconfigured if they trust public OIDC providers like GitHub or GitLab without properly restricting the `sub` claim. Without this restriction, any user on these platforms could potentially assume the role, leading to unauthorized access to AWS resources.

* **Hard-Coded Azure Service Principal Credentials**: An Azure Service Principal intended for use within a GitHub Action might have its credentials hard-coded into the pipeline's configuration files. If these files are stored in a publicly accessible repository or are otherwise exposed, attackers can obtain the credentials and authenticate as the service principal, gaining access to Azure resources with the associated permissions.

## How To Prevent
* **Use OIDC for Secure Authentication**
  - Replace static credentials with short-lived, dynamically generated tokens using OIDC.
  - Validate tokens strictly, including issuer, audience, and claims.
* **Enforce Least Privilege**
  - Limit CI/CD pipeline permissions to only what is necessary.
  - Restrict trust relationships in IAM roles and OIDC configurations.
* **Avoid Hard-Coded Credentials**
  - Store secrets securely with tools like AWS Secrets Manager, Azure Key Vault, or HashiCorp Vault.
  - Regularly scan repositories and configurations for exposed credentials.

## References

* [Exploiting Misconfigured GitLab OIDC AWS IAM Roles](https://hackingthe.cloud/aws/exploitation/Misconfigured_Resource-Based_Policies/exploiting_misconfigured_gitlab_oidc_aws_iam_roles/)

* [Security Recommendations for AWS Access in GitHub Actions](https://github.com/aws-actions/configure-aws-credentials#security-recommendations)



## Data Points

* **CSA NHI Report** - 32% of times configuration error was the cause for NHI-related security incidents. (4/10)


# NHI7:2025 Long-Lived Secrets

| Threat agents/Attack vectors                                                                                                                                                                     | Security Weakness                                                                                                                                                    | Impacts                                                                                                                                                             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Exploitability: **Hard**                                                                                                                                                                        | Prevalence: **Widespread**<br>Detectability: **Easy**                                                                                                               | Technical: **Severe**<br>Business: **Specific**                                                                                                                    |
| Successfully exploiting a Long-Lived Secret requires the threat agent to first gain access to the secret value. Therefore, Long-Lived Secret attacks depend on a separate initial access vector. | Long-Lived Secrets are extremely common in modern environments. This is due to the challenges associated with rotation and low availability of ephemeral solutions. Detecting Long-Lived Secrets is easy given the majority of secret managers enable users to see the amount of time that has passed since rotation. | Secrets tend to hold credentials for high-impact NHI (such as API Keys and Database connection strings).|


## Description

Long-lived Secrets refers to the use of sensitive NHIs such as API keys, tokens, encryption keys, and certificates with expiration dates that are too far in the future or that don’t expire at all. Developers frequently use these secrets to enable applications to authenticate and interact with various services and resources within an organization. Oftentimes, these secrets can be breached or leak (see [Secret Leakage](https://owasp.org/www-project-non-human-identities-top-10/2025/2-secret-leakage/)). If a breached secret is long-lived, it provides attackers with access to sensitive services without any time constraints.

## Example Attack Scenarios

* **Privilege Escalation via Stale Sensitive Access Token:** An attacker with low-level privileges in the corporate network identifies a year-old data dump. The dump contains a sensitive Access Token with admin privileges. The attacker leverages the sensitive Access Token to raise privileges in the network.
* **Session Hijacking via Stolen Long-Lived Cookies:** A web session cookie is set to be long-lived. An infostealer campaign dumps cookies from one browser in the corporate network. The infostealer then sells that cookie to an attacker who leverages the session cookie to breach the corporate network.

## How To Prevent

* **Enable Automated Key Rotation:** Automating the rotation of API keys or credentials using cloud-native tools or simple scripts reduces manual effort and ensures credentials are not long-lived.
* **Implement Short-Lived Credentials:** Many cloud platforms like AWS and Azure provide built-in mechanisms to use temporary credentials that automatically expire and refresh after performing the task they made for. 
* **Adopt Zero Trust Principles:** Require re-authentication for NHIs accessing sensitive resources or performing high-risk actions.
* **Enforce Principle of Least Privilege:** Grant only the minimum permissions necessary for the NHI to perform its tasks, reducing the impact of credential compromise.

## References
* Rabbit Inc. API Key Leak (June 2024) - [link](https://www.doppler.com/blog/updated-data-breaches-caused-by-leaks-in-2024)
* Hugging Face Space Secrets Leak Disclosure (May 2024) - [link](https://huggingface.co/blog/space-secrets-disclosure)
* Snowstorm surrounding the recent Snowflake “hack” (May 2024) - [link](https://medium.com/@ronilichtman/snowstorm-surrounding-the-recent-snowflake-hack-ab7e51e0c5be)
* Employee Personal GitHub Repos Expose Internal Azure and Red Hat Secrets (May 2024) - [link](https://www.aquasec.com/blog/github-repos-expose-azure-and-red-hat-secrets/)
* Microsoft SAS Token Breach (September 2023) - [link](https://www.wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers)
* CircleCI Breach (January 2023) - [link](https://circleci.com/blog/jan-4-2023-incident-report/)
* Microsoft Azure Site Recovery Privilege Escalation (July 2022) - [link](https://www.tenable.com/security/research/tra-2022-26)


## Data points
* [Datadog State of the Cloud 2024](https://www.datadoghq.com/state-of-cloud-security/)
    * 46% of AWS orgs users use long-lived console credentials
    * 60% of keys across cloud providers have age > 1 year
* [CSA NHI Report](https://cloudsecurityalliance.org/artifacts/state-of-non-human-identity-security-survey-report) 
    * 45% of times lack of credential rotation were the cause for NHI-related security incidents (1/10)
    * 26% of organizations need management of secrets lifecycle as the most important capability of an NHI tool (1/16)
    * 51% of organizations have no formal process to offboard or revoke long-lived API keys
* [Orca Security State of the Cloud Security report 2022](https://orca.security/wp-content/uploads/2022/09/2022-State-of-Public-Cloud-Security-Report.pdf)
    * 80% of organizations have KMS rotation disabled
    * 79% of organizations have at least one access key older than 90 days


# NHI8:2024 Environment Isolation NHI

| Threat agents/Attack vectors                                                                                                                                                                     | Security Weakness                                                                                                             | Impacts                                                                                                                                                             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Exploitability: **Average**                                                                                                                                                                        | Prevalence: **Uncommon**<br>Detectability: **Hard**                                                                        | Technical: **Moderate**<br>Business: **Specific**                                                                                                                    |
| Successfully exploiting an unisolated NHI requires the threat agent to first gain access to the test environment. That said, test environments tend to have significantly less protections in place than production environments. | NHIs are not commonly re-used between non-prod and prod environments. Detecting unisolated NHI is difficult given the high variability of workload and environment permutations that can be using the same NHI. | The impact of isolated NHI depends on the privilege of the associated NHI. Given that the associated NHI is, by nature, in a prod environment, the impact is non-negligible.|


## Description

Environment isolation is a fundamental security practice in cloud application deployment, where separate environments are used for development, testing, staging, and production. This separation ensures that issues in one environment do not affect others, particularly the production environment where real users and sensitive data reside.
Non-human identities (NHIs), such as service accounts, API keys, and roles, are often utilized during the deployment process and throughout an application's lifecycle. However, reusing the same NHIs across multiple environments—especially between testing and production—can introduce significant security vulnerabilities. If an NHI used in a less secure testing environment has permissions to access production resources, an attacker who compromises the testing environment could leverage this NHI to infiltrate the production environment.
To mitigate these risks, it is critical to enforce strict isolation of NHIs based on the environments in which they operate. This involves:


* **Using Separate NHIs for Each Environment:** Assign unique NHIs to each environment to prevent cross-environment access.
* **Applying the Principle of Least Privilege:** Limit NHIs' permissions to only what is necessary for their specific environment.
* **Implementing Environment-Specific Access Controls:** Ensure that NHIs in non-production environments cannot access production resources.
* **Regular Auditing and Monitoring:** Continuously monitor NHIs for any unauthorized access attempts or anomalies.

By isolating environments and the NHIs associated with them, organizations can significantly reduce the attack surface and prevent potential breaches from propagating across environments.

## Example Attack Scenarios

* **Shared AWS Access Keys Across Environments:** An AWS access key is used in both testing and production environments to access Amazon S3 buckets. While intended for accessing mock data in the testing environment, the key also has permissions to access sensitive production data. If the testing environment is compromised, an attacker could use the shared access key to retrieve or manipulate production data, leading to data breaches or service disruptions.
* **Shared Azure System-assigned Managed Identity across subscriptions:** A system-assigned managed identity allows resources to use it both in a test subscription and a production subscription and has permissions to resources in both subscriptions. This configuration allows processes in the testing environment to access resources in the production environment. If an attacker gains access to the testing environment, they could exploit the managed identity gaining unauthorized access to critical resources and potentially compromising the entire production environment.


## How To Prevent
* **Strict Environment Isolation for NHIs:** Assign unique NHIs to each environment (development, testing, staging, production) to ensure that access credentials or identities in one environment cannot be reused in another.
* **Apply the Principle of Least Privilege (PoLP):** Grant NHIs only the minimal permissions required for their specific tasks within their designated environments. This minimizes the potential damage if an NHI is compromised.
* **Enforce Environment-Specific Access Controls:** Configure access policies so that NHIs in non-production environments (e.g., testing) cannot interact with or access resources in the production environment.
* **Segregate Infrastructure for Sensitive Resources:** Use separate resource groups, subscriptions, or accounts to isolate production from non-production environments. This ensures that even with an NHI compromise, the blast radius is limited to its environment.


## References
* [AWS Recommendations on Workload Isolation](https://aws.amazon.com/solutions/guidance/workload-isolation-on-aws/)

## Data points
* **CSA NHI Report** - 32% of times configuration error was the cause for NHI-related security incidents. (4/10)


# NHI9:2025 NHI Reuse

| Threat agents/Attack vectors | Security Weakness                                                                                                                                                                                                                                                                                                                | Impacts                                       |
|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| Exploitability: **Hard**    | Prevalence: **Widespread**<br>Detectability: **Hard**                                                                                                                                                                                                                                                                           | Technical: **Low**<br>Business: **Specific** |
| Successfully exploiting a Re-used NHI requires the threat agent to first gain access to the environment. Therefore, NHI Reuse is dependent on a separate initial access vector. | NHIs are very commonly reused because tailor fitting NHI for each workload is difficult. Common cases include the use of a single AWS IAM Role for multiple workloads or the use of a single API key for multiple workloads. Detecting NHI reuse is difficult given the high variability of workloads that can be using the NHI. | NHI Reuse impact depends on the privilege of the associated NHI. If least-privilege is adopted, this impact is Low. |

### Description

Non-Human Identities (NHIs), such as service accounts, API keys, and machine credentials, play a critical role in enabling applications and services to authenticate and access necessary resources. However, reusing the same NHI across different applications, services, or components—even if they are deployed together—introduces significant security risks. If an NHI is compromised in one area, an attacker can exploit it to gain unauthorized access to other parts of the system that use the same credentials. 

In addition to these risks, the reuse of NHIs can complicate breach mitigation actions and impact audits.   

To minimize these risks, it's essential to assign unique NHIs to each application or service. This approach adheres to the principle of least privilege, ensuring that each NHI has only the permissions necessary for its specific function. By isolating NHIs, organizations can contain potential breaches and prevent attackers from moving laterally within the environment.

### Examples

* **Kubernetes Service Account Reuse**: In a Kubernetes cluster, multiple pods can share the same Kubernetes service account, including critical pods responsible for orchestration tasks. If one pod has a vulnerability and gets compromised, an attacker can use the shared service account to perform actions across the cluster. This could lead to unauthorized access to sensitive data, manipulation of workloads, or even full control over the cluster's resources.
* **Shared API Keys Between Applications**: An organization uses the same API key for multiple applications to access a third-party service. If one application is compromised and the API key is exposed, the attacker can use it to access or manipulate data across all applications that use the shared key, potentially leading to a widespread breach.
* **Reused Cloud Credentials**: Different services within an organization utilize the same cloud credentials (e.g., AWS IAM roles, Azure service principals) to interact with cloud resources. If an attacker obtains these credentials from a less secure service, they can access critical resources used by more secure services, bypassing isolation mechanisms and escalating the attack.

## How To Prevent

* **Assign Unique NHIs to Each Application or Service**
   - Ensure that each logical system component is granted a unique NHI which it operates under
   - Ensure that the ability to authenticate as the assigned NHI is limited to the associated system component
* **Assign Unique NHIs in Each Environment**
   - Ensure that each logical environment uses distinct NHIs when interacting with other systems or environments
* **Enforce the Principle of Least Privilege**
   - Ensure that NHIs are only granted the minimal level of access required for their function
* **Audit and Review the Use of NHIs**
   - Audit all NHIs along with their access grants and assigned system components
   - Review, on a regular basis, that NHIs are not reused and that they continue to follow the principle of least privilege for their function

### References

* [Kubernetes: Managing Service Accounts](https://kubernetes.io/docs/reference/access-authn-authz/service-accounts-admin/)
* [OWASP: Principle of Least Privilege](https://owasp.org/www-community/Access_Control)
* [AWS Identity and Access Management Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
* [Azure Service Principal Security](https://docs.microsoft.com/en-us/azure/active-directory/develop/howto-create-service-principal-portal)
* [Google Cloud: Best Practices for Managing Service Accounts](https://cloud.google.com/iam/docs/best-practices-service-accounts)
* [Chronicle cross-customer bucket access](https://cloud.google.com/support/bulletins#gcp-2023-028)

### Data Points

- **Cloud Vulnerability Database** \- Chronicle cross-customer bucket access
- **CSA NHI Report** \- 14% of organizations need consumer identification as the most important capability of an NHI tool. (11/16)
- **Recent Breach** \- .env file Breach \- [link](https://medium.com/@ronilichtman/large-scale-extortion-via-secrets-in-env-files-why-secret-vaults-just-arent-enough-9b4c568724ca)


# NHI10:2025 Human Use of NHI

| Threat Agents & Attack Vectors                    | Security Weakness                                                                                          | Impact                                         |
|---------------------------------------------------|-------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| Exploitability: **Hard**            | Prevalence: **Common**<br>Detectability: **Hard**                       | Technical: **Low**<br>Business: **Specific**     |
| Successfully exploiting Human use of NHI requires the threat agent first to gain access to the environment. Therefore, Human use of NHI attacks depends on a separate initial access vector. | Developers often impersonate service accounts to debug issues.<br>Most NHI providers do not provide tooling to differentiate between workloads assuming the NHI and humans assuming the NHI.      | Human use of NHI impact depends on the privilege of the associated NHI.<br>If least-privilege is adopted, this impact is Low. 

## Description
Non-human identities (NHIs)—such as service accounts, API tokens, and workload identities—are designed for programmatic access to cloud resources and services. They enable applications, services, and automated processes to function securely without human intervention. However, during application development and maintenance, developers or administrators may misuse these NHIs for manual tasks that should be performed using individual human identities with appropriate privileges.
This practice introduces significant security risks: 
- Elevated privileges beyond necessity
 - Lack of detailed auditing and accountability
 - Indistinguishable activity between humans and automation
 - Obfuscation by attackers


## Example Scenarios
- **Administrators Using Service Account Credentials:**  An IT administrator uses a service account's credentials to log into cloud management consoles for convenience. This service account has extensive permissions intended for automated deployment tasks. The administrator now has access beyond their role's requirements, and any actions they perform are logged under the service account, obscuring accountability.
- **Developers Executing Commands with NHIs:** A developer manually runs scripts or commands using an NHI that has permissions to production environments. If the developer makes an error or performs unauthorized changes, it becomes difficult to trace the activity back to them, as logs attribute the actions to the NHI.
- **Shared API Tokens Among Team Members:** A team shares an API token associated with a service account to access certain resources quickly. This token has broad access rights. If any team member's environment is compromised, the attacker can use the shared token to access sensitive systems, and it would be challenging to identify the source of the breach.
- **Bypassing Security Controls:** An employee uses an NHI to access resources that are restricted under their user account due to policies like MFA requirements or IP address restrictions. This undermines the organization's security posture and can lead to unauthorized data access.
- **Attackers Leveraging NHIs for Persistence:** After compromising an environment, an attacker obtains NHI credentials and uses them to maintain access. Since NHIs are not subject to regular password changes or MFA, the attacker can persist in the environment undetected for extended periods.

## How to Prevent
- **Use dedicated identities:** Use dedicated human identities with appropriate roles and permissions for debugging or maintenance tasks.
- **Audit and Monitor NHI Activity:** Use tools or platforms that support auditing and tracking of NHI usage, making human use detectable and accountable.
- **Use Context-Aware Access Controls:** Use conditional access policies that detect and block human access to NHIs based on suspicious patterns.
- **Educate Developers and Administrators:** Provide training on the risks of using NHIs manually and provide alternative access methods to ensure secure access practices.

## References
- [Microsoft Azure: Best Practices for Securing Service Accounts](https://docs.microsoft.com/en-us/azure/security/fundamentals/service-accounts)
- [AWS Security Blog: Best Practices for Managing AWS Access Keys](https://aws.amazon.com/blogs/security/best-practices-for-managing-aws-access-keys/)
- [Google Cloud: Best practices for managing service account keys](https://cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys)


## Data Points
- [Anetac Report: 75 Percent of Organizations Misuse Service Accounts, Leading to Critical Security Risks](https://cioinfluence.com/security/anetac-report-75-percent-of-organizations-misuse-service-accounts-leading-to-critical-security-risks/)
- CSA NHI Report - 32% of organizations put service accounts as most challenging to manage. (1/16)
- CSA NHI Report - 26% of organizations believe that over 50% of their service accounts are over-privileged


# Open-Source Detection Resources

The NHI Top 10 describes what can go wrong. This page indexes free, open-source tooling that helps organizations *assess* their own exposure to those risks.

Listing here is not an endorsement. It is a vendor-neutral, community-maintained index. Tools are added by pull request and must meet the inclusion criteria below. The same criteria apply to every entry, including the first.

## Inclusion Criteria

A tool may be listed if it:

1. Is open source under an OSI-approved license.
2. Is read-only by default where technically feasible, or clearly documents any write or remediation actions.
3. Maps to at least one NHI Top 10 risk, stated explicitly in its entry.
4. Documents how it handles collected metadata — where it is stored, and whether anything leaves the user's environment.

## Entry Format

Each tool is one row with these fields:

| Field | Description |
|---|---|
| Tool | Name and repository link |
| NHI risk ID(s) | The NHI Top 10 risks the tool's checks map to |
| Identity types | e.g. GitHub App, PAT, OAuth app, service account, cloud workload identity, CI/CD token |
| Environment(s) | e.g. GitHub, Entra ID, Google Workspace, AWS, Kubernetes |
| Access | Permissions required; read-only (yes/no) |
| Evidence produced | What it surfaces (e.g. stale owner, unused credential, excessive scope, missing rotation) |
| Blind spots / false positives | Known limitations |
| Metadata handling | Where collected data is stored and whether it leaves the environment |
| License & maintenance | License; whether actively maintained |

## Tools

Add tools below via pull request, one row per tool, in the format above. Each entry must meet the inclusion criteria.

| Tool | NHI risk ID(s) | Identity types | Environment(s) | Access | Evidence produced | Blind spots / false positives | Metadata handling | License & maintenance |
|---|---|---|---|---|---|---|---|---|
| *Tool name + repo* | *NHI1, NHI5* | *GitHub App, PAT* | *GitHub* | *read-only* | *stale / over-scoped credentials* | *…* | *local; no telemetry* | *MIT; active* |
| [gh-iga](https://github.com/abhishek20c/gh-iga) | NHI1, NHI3, NHI5, NHI7 | GitHub Apps, SSH deploy keys, Actions secrets, Actions `GITHUB_TOKEN` (plus webhook integrations as a third-party surface) | GitHub | `repo` + `read:org` + `admin:org`; read-only (single PAT) | Over-permissioned & org-wide apps, suspended apps; read-write & stale deploy keys; unrotated Actions secrets; webhooks with no secret / insecure transport; read-write `GITHUB_TOKEN` default; Actions able to approve PRs | Repos where the token lacks admin are silently skipped (their keys/secrets/webhooks/workflow settings won't appear); GitHub App inventory is org-only; staleness thresholds are heuristic (deploy keys 90d, secrets 365d by default) | All local; no telemetry; secret values never read | MIT; actively maintained |


# Release Notes

* 2024-Dec-09: Initial version of the 2025 NHI Top 10 Released
* 2024-Dec-10: Main website of the NHI Top 10 updated to point at the new 2025 NHI Top 10 sub-website
* 2024-Dec-16: NHI:5 - Overprivileged NHI page uploaded
* 2024-Dec-19: NHI:3 - Vulnerable Third-Party NHI page uploaded
* 2024-Dec-19: NHI:1 - Improper Offboarding page uploaded
* 2024-Dec-19: NHI:4 - Insecure Authentication page uploaded
* 2024-Dec-19: NHI:9 - NHI Reuse page uploaded
* 2024-Dec-19: NHI:6 - Insecure Cloud Deployment Configurations page uploaded
* 2024-Dec-20: NHI:10 - Human Use of NHI page uploaded
* 2024-Dec-20: NHI:8 - Environment Isolation page uploaded
* 2024-Dec-20: NHI:2 - Secret Leakage page uploaded
* 2024-Dec-23: NHI:7 - Long-Lived secret page uploaded
* 2024-Dec-23: Meta pages uploaded
* 2024-Dec-24: The OWASP NHI Top 10 2025 Project is live!
