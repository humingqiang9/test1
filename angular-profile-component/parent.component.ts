import { Component } from '@angular/core';
import { UserProfile } from './user-profile.component';

@Component({
  selector: 'app-parent-component',
  template: `
    <h1>User Profile Demo</h1>
    <app-user-profile [user]="sampleUser"></app-user-profile>
  `
})
export class ParentComponent {
  sampleUser: UserProfile = {
    id: 1,
    name: 'John Doe',
    email: 'john.doe@example.com',
    avatarUrl: 'https://via.placeholder.com/150',
    bio: 'Software developer with a passion for creating amazing web applications.',
    location: 'San Francisco, CA',
    website: 'https://johndoe.com',
    joinDate: 'January 2022'
  };
}