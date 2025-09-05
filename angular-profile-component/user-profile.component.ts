import { Component, Input } from '@angular/core';

export interface UserProfile {
  id: number;
  name: string;
  email: string;
  avatarUrl?: string;
  bio?: string;
  location?: string;
  website?: string;
  joinDate?: string;
}

@Component({
  selector: 'app-user-profile',
  template: `
    <div class="profile-container" *ngIf="user">
      <div class="profile-header">
        <img *ngIf="user.avatarUrl" [src]="user.avatarUrl" alt="{{user.name}}" class="profile-avatar">
        <div class="profile-basic-info">
          <h2>{{ user.name }}</h2>
          <p class="profile-email">{{ user.email }}</p>
        </div>
      </div>
      
      <div class="profile-details" *ngIf="user.bio || user.location || user.website || user.joinDate">
        <div class="profile-bio" *ngIf="user.bio">
          <h3>Bio</h3>
          <p>{{ user.bio }}</p>
        </div>
        
        <div class="profile-metadata">
          <div class="profile-location" *ngIf="user.location">
            <strong>Location:</strong> {{ user.location }}
          </div>
          <div class="profile-website" *ngIf="user.website">
            <strong>Website:</strong> <a [href]="user.website" target="_blank">{{ user.website }}</a>
          </div>
          <div class="profile-join-date" *ngIf="user.joinDate">
            <strong>Member since:</strong> {{ user.joinDate }}
          </div>
        </div>
      </div>
    </div>
  `,
  styles: [`
    .profile-container {
      max-width: 600px;
      margin: 20px auto;
      padding: 20px;
      border: 1px solid #ddd;
      border-radius: 8px;
      box-shadow: 0 2px 4px rgba(0,0,0,0.1);
      font-family: Arial, sans-serif;
    }
    
    .profile-header {
      display: flex;
      align-items: center;
      margin-bottom: 20px;
    }
    
    .profile-avatar {
      width: 80px;
      height: 80px;
      border-radius: 50%;
      object-fit: cover;
      margin-right: 20px;
    }
    
    .profile-basic-info h2 {
      margin: 0 0 5px 0;
      color: #333;
    }
    
    .profile-email {
      margin: 0;
      color: #666;
    }
    
    .profile-details h3 {
      margin-top: 0;
      color: #444;
    }
    
    .profile-metadata {
      background-color: #f5f5f5;
      padding: 15px;
      border-radius: 4px;
    }
    
    .profile-metadata div {
      margin-bottom: 8px;
    }
    
    .profile-metadata div:last-child {
      margin-bottom: 0;
    }
    
    .profile-website a {
      color: #0066cc;
      text-decoration: none;
    }
    
    .profile-website a:hover {
      text-decoration: underline;
    }
  `]
})
export class UserProfileComponent {
  @Input() user: UserProfile | null = null;
}