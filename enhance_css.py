#!/usr/bin/env python3
"""Enhance the CSS for better aesthetics."""
import os

# Use forward slashes and raw string to handle spaces in path
CSS_PATH = r'C:/Users/Nathans first comput/knox/content/style.css'

content = open(CSS_PATH, 'r').read()

new_css = """:root{
  --fg:#1a1a1a; --muted:#666666; --accent:#1f4e79; --accent2:#2e7d32;
  --border:#dddddd; --card:#f8f9fa; --ok:#2e7d32; --danger:#c62828;
  --bg: #ffffff;
}
*{box-sizing:border-box; margin:0; padding:0;}
body{
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  line-height: 1.75; color: var(--fg); background: var(--bg);
  padding-top: 70px;
}
a{color: var(--accent); text-decoration: none;}
a:hover{text-decoration: underline;}
img{max-width:100%; display:block;}
img.border-radius{border-radius: 12px;}

/* Header */
.site-header{
  background: var(--bg); color: #fff; padding: 0; position: sticky;
  top: 0; z-index: 100; border-bottom: 1px solid var(--border);
  box-shadow: 0 2px 12px rgba(0,0,0,.06);
}
.header-inner{
  max-width: 1200px; margin: 0 auto; padding: 0 24px;
  display: flex; align-items: center; justify-content: space-between;
  height: 70px;
}
.logo{display: flex; align-items: center; gap: 12px;}
.logo-icon{
  width: 44px; height: 44px; background: var(--accent); color: #fff;
  border-radius: 12px; display: flex; align-items: center; justify-content: center;
  font-size: 22px; font-weight: 700;
}
.logo h1{font-size: 22px; font-weight: 700; color: #1a1a1a; margin: 0; letter-spacing: -.5px;}
.logo span{font-size: 12px; color: var(--muted); font-weight: 500; letter-spacing: .5px;}
.site-nav{display: flex; gap: 4px;}
.site-nav a{
  color: #333; font-size: 14px; font-weight: 600;
  padding: 8px 14px; border-radius: 8px; transition: all .2s;
}
.site-nav a:hover{background: #f0f0f0; color: var(--accent);}

/* Hero */
.hero{
  background: linear-gradient(135deg, #1f4e79 0%, #2e7d32 100%);
  color: #fff; padding: 80px 0; text-align: center; position: relative;
}
.hero::after{
  content: ''; position: absolute; inset: 0; background: url('data:image/svg+xml,%3Csvg width="60" height="60" viewBox="0 0 60 60" xmlns="http://www.w3.org/2000/svg"%3E%3Cpath d="M30 5 L55 25 L30 45 L5 25 Z" fill="none" stroke="rgba(255,255,255,.05)" stroke-width="1"/%3E%3Cpath d="M30 5 L30 45 M5 25 L55 25" stroke="rgba(255,255,255,.1)" stroke-width="1"/%3E%3C/svg%3E') repeat; opacity: .5;
}
.hero-content{max-width: 750px; margin: 0 auto; position: relative; z-index: 1;}
.hero h1{font-size: 48px; line-height: 1.15; margin-bottom: 20px; color: #fff; font-weight: 800;}
.hero p{font-size: 18px; color: #e8eaf0; margin-bottom: 32px; max-width: 600px; margin-left: auto; margin-right: auto;}
.hero-actions{display: flex; flex-wrap: wrap; gap: 14px; justify-content: center;}

.btn{
  display: inline-block; padding: 14px 28px; border-radius: 10px;
  font-weight: 700; font-size: 16px; cursor: pointer; transition: all .2s;
  text-decoration: none; border: none;
}
.btn:hover{transform: translateY(-2px); box-shadow: 0 6px 20px rgba(0,0,0,.15);}
.btn-primary{background: #2e7d32; color: #fff;}
.btn-primary:hover{background: #256428;}
.btn-secondary{background: #fff; color: #1f4e79; border: 2px solid #1f4e79;}
.btn-secondary:hover{background: #f0f0f0;}

/* Container */
.container{max-width: 1200px; margin: 0 auto; padding: 0 24px;}

/* Sections */
section{padding: 56px 0; border-bottom: 1px solid var(--border);}
.section-title{
  font-size: 30px; color: #1a1a1a; margin-bottom: 24px; padding-bottom: 14px;
  border-bottom: 3px solid var(--accent);
  font-weight: 800; letter-spacing: -.5px;
}

/* Category grid */
.category-grid{
  display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 20px;
}
.category-card{
  background: #fff; border: 1px solid var(--border); border-radius: 14px;
  padding: 24px; transition: all .2s; position: relative;
  overflow: hidden;
}
.category-card::before{
  content: ''; position: absolute; top: 0; left: 0; right: 0; height: 4px;
  background: linear-gradient(90deg, var(--accent), var(--accent2));
}
.category-card:hover{transform: translateY(-4px); box-shadow: 0 8px 24px rgba(0,0,0,.12);}
.card-icon{font-size: 36px; margin-bottom: 12px;}
.category-card h3{font-size: 18px; margin-bottom: 8px; color: #1a1a1a; font-weight: 700;}
.category-card p{font-size: 14px; color: var(--muted); margin-bottom: 12px;}
.category-card a{color: var(--accent); font-weight: 700; display: inline-block;}

/* Featured guides */
.featured-grid{
  display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 24px;
}
.featured-card{
  background: #fff; border: 1px solid var(--border); border-radius: 14px;
  padding: 28px; transition: all .2s; box-shadow: 0 2px 8px rgba(0,0,0,.05);
}
.featured-card:hover{transform: translateY(-4px); box-shadow: 0 8px 24px rgba(0,0,0,.12);}
.featured-icon{font-size: 44px; margin-bottom: 14px;}
.featured-card h3{font-size: 20px; margin-bottom: 8px; color: #1a1a1a; font-weight: 700;}
.featured-card p{font-size: 15px; color: var(--muted); margin-bottom: 14px;}
.featured-card a{color: var(--accent); font-weight: 700; display: inline-block;}

/* Post grid */
.post-grid{
  display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 24px;
}
.post-card{
  background: #fff; border: 1px solid var(--border); border-radius: 14px;
  padding: 24px; display: flex; gap: 20px; align-items: center;
  transition: all .2s; box-shadow: 0 2px 8px rgba(0,0,0,.05);
}
.post-card:hover{transform: translateY(-4px); box-shadow: 0 8px 24px rgba(0,0,0,.12);}
.post-thumb{
  width: 80px; height: 80px; border-radius: 12px; background: #f0f0f0;
  display: flex; align-items: center; justify-content: center; font-size: 28px; flex-shrink: 0;
}
.post-content{flex: 1;}
.post-content h3{font-size: 17px; margin-bottom: 6px; color: #1a1a1a; font-weight: 700;}
.post-content p{font-size: 14px; color: var(--muted); margin-bottom: 10px;}
.post-content a{color: var(--accent); font-weight: 700; display: inline-block;}

/* About */
.about{display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center;}
.about-text h2{font-size: 30px; color: #1a1a1a; margin-bottom: 16px; font-weight: 800;}
.about-text p{margin-bottom: 12px; color: var(--muted);}
.about-stats{display: flex; gap: 24px; margin-top: 24px; flex-wrap: wrap;}
.stat{
  padding: 20px; background: var(--card); border-radius: 12px; text-align: center;
}
.stat-number{font-size: 36px; font-weight: 800; color: var(--accent); line-height: 1;}
.stat-label{font-size: 13px; color: var(--muted);}

/* CTA */
.cta-section{
  background: linear-gradient(135deg, #2e7d32 0%, #1b5e20 100%);
  color: #fff; border-radius: 16px; padding: 56px; text-align: center;
  margin: 40px -24px; box-shadow: 0 8px 24px rgba(46,125,50,.2);
}
.cta-content h3{font-size: 34px; margin-bottom: 14px; font-weight: 800;}
.cta-content p{font-size: 18px; color: #e8f5e9; margin-bottom: 24px; max-width: 600px; margin-left: auto; margin-right: auto;}
.cta-section .btn-primary{background: #fff; color: #1b5e20;}

/* Footer */
.site-footer{
  background: #111; color: #fff; padding: 60px 0 0; margin-top: 60px;
}
.footer-inner{
  max-width: 1200px; margin: 0 auto; padding: 0 24px;
  display: grid; grid-template-columns: 2fr 1fr 1fr 1.5fr; gap: 32px;
}
.footer-brand .logo h3{font-size: 20px; margin: 0 0 6px; color: #fff; font-weight: 800;}
.footer-brand .logo span{font-size: 14px; color: #aaa; margin: 0;}
.footer-links h4{font-size: 16px; margin-bottom: 14px; color: #fff; font-weight: 700;}
.footer-links ul{list-style: none;}
.footer-links li{margin-bottom: 8px;}
.footer-links a:hover{color: #fff;}
.footer-newsletter h4{font-size: 16px; margin-bottom: 12px; color: #fff; font-weight: 700;}
.footer-newsletter p{font-size: 14px; color: #aaa; margin-bottom: 12px;}
.newsletter-form{display: flex; gap: 8px;}
.newsletter-form input{
  flex: 1; padding: 12px 16px; border-radius: 8px; border: none;
  font-size: 14px; background: #333; color: #fff;
}
.newsletter-form input:focus{outline: 2px solid var(--accent);}
.newsletter-form button{
  padding: 12px 20px; border-radius: 8px; background: var(--accent); color: #fff;
  font-weight: 700; cursor: pointer; transition: background .2s; border: none;
}
.newsletter-form button:hover{background: #333;}
.footer-bottom{
  text-align: center; padding: 24px 24px 20px; font-size: 13px;
  color: #555; border-top: 1px solid #222; margin-top: 40px;
}

/* Content styling */
main{max-width: 820px; margin: 0 auto; padding: 32px 20px 60px;}
h1{font-size: 28px; line-height: 1.25; margin-bottom: 16px; color: #1a1a1a; font-weight: 800;}
h2{font-size: 24px; line-height: 1.3; margin: 32px 0 16px; color: #1a1a1a; font-weight: 700;}
h3{font-size: 20px; margin: 24px 0 12px; color: #1a1a1a; font-weight: 700;}
h4{font-size: 17px; margin: 20px 0 8px; color: #333; font-weight: 600;}

/* Article metadata */
.article-meta{
  font-size: 13px; color: var(--muted); margin-bottom: 24px;
  padding: 12px 16px; background: var(--card); border-radius: 8px;
}
.answer{font-size: 17px; line-height: 1.8; color: #333;}
.answer p{margin-bottom: 14px;}
.answer strong{color: #1a1a1a;}

/* Steps list */
.steps{list-style: none; counter-reset: step; margin: 20px 0;}
.steps li{
  counter-increment: step; margin-bottom: 16px; padding-left: 40px; position: relative;
}
.steps li::before{
  content: counter(step); position: absolute; left: 0; top: 0;
  width: 28px; height: 28px; border-radius: 50%;
  background: var(--accent); color: #fff; font-size: 13px; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
}

/* FAQ */
.faq{padding: 40px 0;}
.faq-item{margin-bottom: 20px;}
.faq-question{
  font-size: 18px; font-weight: 700; color: #1a1a1a; cursor: pointer;
  padding: 12px 0; border-bottom: 1px solid var(--border);
}
.faq-answer{font-size: 15px; color: var(--muted); padding: 12px 0 16px;}
.faq-answer p{margin-bottom: 8px;}

/* Loading animation */
@keyframes fadeIn{from{opacity:0; transform: translateY(20px);} to{opacity:1; transform: translateY(0);}}
main{animation: fadeIn 0.6s ease;}

/* Responsive */
@media(max-width: 768px){
  .site-header .header-inner{position: static; height: auto;}
  .site-nav{display: none;}
  .hero h1{font-size: 32px;}
  .hero p{font-size: 16px;}
  .about{grid-template-columns: 1fr;}
  .footer-inner{grid-template-columns: 1fr 1fr;}
  .cta-section{padding: 40px 24px; margin: 20px -24px;}
}
"""

# Use forward slashes and raw string to handle spaces in path
CSS_PATH = r'C:/Users/Nathans first comput/knox/content/style.css'
open(CSS_PATH, 'w').write(new_css)
print('CSS updated successfully')
